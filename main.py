import json
import os
import argparse
import csv
from datetime import datetime
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, WebsiteCheck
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
UPTIME_FILE = os.path.join(
    os.path.dirname(__file__),
    "uptime.csv"
)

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

# Save website results in CSV
def save_uptime(result):

    file_exists = os.path.exists(UPTIME_FILE)

    with open(UPTIME_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "time",
                "url",
                "status_code",
                "response_ms",
                "status"
            ])

        writer.writerow([
            datetime.now().isoformat(),
            result["url"],
            result["status_code"],
            result["response_ms"],
            result["status"]
        ])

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

# Website uptime report
def show_report():

    if not os.path.exists(UPTIME_FILE):
        print("No uptime data available!")
        return

    site_data = {}

    with open(UPTIME_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            url = row["url"]

            if url not in site_data:
                site_data[url] = {
                    "total": 0,
                    "success": 0,
                    "times": []
                }

            site_data[url]["total"] += 1

            # Count successful HTTP responses
            try:
                code = int(row["status_code"])

                if 200 <= code < 300:
                    site_data[url]["success"] += 1

            except (ValueError, TypeError):
                pass

            # Collect response times
            try:
                response = float(row["response_ms"])

                site_data[url]["times"].append(response)

            except (ValueError, TypeError):
                pass

    print("\n========== WEBSITE UPTIME REPORT ==========\n")

    for url, data in site_data.items():

        total = data["total"]
        success = data["success"]

        uptime = (success / total) * 100

        if data["times"]:
            average = sum(data["times"]) / len(data["times"])
        else:
            average = 0

        print("Website:", url)
        print(f"Uptime: {uptime:.2f}%")
        print(f"Average Response Time: {average:.2f} ms")
        print(f"Successful Checks: {success}/{total}")
        print("------------------------------------------")

# Main function
def main():

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Show failure summary"
    )
    parser.add_argument(
    "--report",
    action="store_true",
    help="Show website uptime report"
    )

    args = parser.parse_args()

    if args.summary:
        show_summary()
        return
    if args.report:
        show_report()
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
    # Add website checks
    for site in config["sites"]:
        checks.append(
            WebsiteCheck(site)
        )
    print("\n========== SYSTEM HEALTH MONITOR ==========\n")

    results = []

    for check in checks:

        result = check.run()
        results.append(result)
        if "url" in result:
           save_uptime(result)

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
