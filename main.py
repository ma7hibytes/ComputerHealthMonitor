import json
import os
import argparse
from datetime import datetime
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config

# Enable colours on Windows
os.system("")

# Colour codes
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

# History file
HISTORY_FILE = os.path.join(os.path.dirname(__file__), "history.json")

# Save results in history
def save_history(results):
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            history = json.load(file)
    else:
        history = []

    history.append({
        "timestamp": datetime.now().isoformat(),
        "results": results
    })

    history = history[-50:]

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=2)

# Print failure summary
def show_summary():
    if not os.path.exists(HISTORY_FILE):
        print("No history available yet!")
        return

    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    failure_counts = {}

    for run in history:
        for result in run["results"]:
            name = result["name"]

            if name not in failure_counts:
                failure_counts[name] = 0

            if result["status"] == "FAIL":
                failure_counts[name] += 1

    print("\n========== FAILURE SUMMARY ==========")

    for name, count in failure_counts.items():
        print(f"{name}: {count} failures")

    print("=====================================")

# Main function
def main():

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Show failure summary"
    )

    args = parser.parse_args()

    if args.summary:
        show_summary()
        return

    config = load_config()

    checks = []

    # Add disk check
    checks.append(
        DiskSpaceCheck(config["min_free_percent"])
    )

    # Add folder checks
    for folder in config["folders"]:

        checks.append(
            FolderSizeCheck(
                folder,
                config["max_folder_mb"]
            )
        )

        checks.append(
            LargeFileCheck(
                folder,
                config["max_file_mb"]
            )
        )

    print("\n========== SYSTEM HEALTH MONITOR ==========\n")

    results = []

    for check in checks:

        result = check.run()
        results.append(result)

        status = result["status"]

        if status == "OK":
            color = GREEN
        elif status == "WARN":
            color = YELLOW
        else:
            color = RED

        print(
            f"{result['name']:<22}: "
            f"{color}{status}{RESET} - {result['detail']}"
        )

    save_history(results)

    print("\n========== SUMMARY ==========")
    print("Total checks:", len(results))
    print("Passed:", sum(r["status"] == "OK" for r in results))
    print("Warnings:", sum(r["status"] == "WARN" for r in results))
    print("Failed:", sum(r["status"] == "FAIL" for r in results))

    print("\nResults saved successfully!")

if __name__ == "__main__":
    main()
