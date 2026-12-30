
import os
import shutil
from datetime import datetime

# 1. Convert bytes into readable units
def human_size(num_bytes):

    if num_bytes < 1024:
        return f"{num_bytes} B"

    elif num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.1f} KB"

    elif num_bytes < 1024 ** 3:
        return f"{num_bytes / (1024 ** 2):.1f} MB"

    else:
        return f"{num_bytes / (1024 ** 3):.1f} GB"

# 2. Check disk usage
def disk_usage(path):

    total, used, free = shutil.disk_usage(path)

    return total, used, free

# 3. Calculate total folder size
def folder_size(path):

    total_size = 0

    for root, dirs, files in os.walk(path):

        for name in files:

            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)

            except (PermissionError, OSError):
                continue

    return total_size

# 4. Find the largest files
def largest_files(path, n):

    file_list = []

    for root, dirs, files in os.walk(path):

        for name in files:

            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))

            except (PermissionError, OSError):
                continue

    file_list.sort(reverse=True)

    return file_list[:n]

# 5. Count files by extension
def count_extensions(path):

    extension_count = {}

    for root, dirs, files in os.walk(path):

        for name in files:

            extension = os.path.splitext(name)[1].lower()

            if extension == "":
                extension = "No Extension"

            extension_count[extension] = extension_count.get(extension, 0) + 1

    return extension_count

# 6. Generate computer health report
def generate_report(path):

    total, used, free = disk_usage(path)

    size = folder_size(path)

    biggest = largest_files(path, 5)

    current_time = datetime.now()

    print("\n====================================")
    print("       COMPUTER HEALTH REPORT")
    print("====================================")

    print("Date & Time:", current_time.strftime("%d-%m-%Y %H:%M:%S"))

    print("\nDISK INFORMATION")
    print("Total Space:", human_size(total))
    print("Used Space:", human_size(used))
    print("Free Space:", human_size(free))

    print("\nFOLDER INFORMATION")
    print("Folder:", path)
    print("Folder Size:", human_size(size))

    print("\nTOP 5 LARGEST FILES")

    if biggest:
        for i, (file_size, filepath) in enumerate(biggest, start=1):
            print(f"{i}. {os.path.basename(filepath)} - {human_size(file_size)}")
            print("   Location:", filepath)
    else:
        print("No accessible files found.")

    print("\nFILE TYPE SUMMARY")
    extensions = count_extensions(path)
    for ext, count in sorted(extensions.items()):
        print(f"{ext}: {count} files")
        
    print("\n====================================")

# 7. Save summary to log file
def save_log(free, total, size):

    free_percent = (free / total) * 100

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    with open("health_log.txt", "a") as file:

        file.write(
            f"{current_time} | Free Disk: {free_percent:.1f}% | Folder Size: {human_size(size)}\n"
        )

# 8. Main program
def main():

    path = input(
        "Enter folder path to scan (Press Enter for Downloads): "
    ).strip()

    if path == "":
        path = os.path.join(os.path.expanduser("~"), "Downloads")

    if not os.path.isdir(path):
        print("\nSorry! The folder does not exist.")
        print("Please enter a valid folder path.")
        return

    try:
        generate_report(path)

        total, used, free = disk_usage(path)
        size = folder_size(path)

        save_log(free, total, size)

        print("\nReport saved successfully in health_log.txt!")

    except OSError as error:
        print("\nUnable to complete the report:", error)

# Start the program
if __name__ == "__main__":
    main()
import os
import shutil
from datetime import datetime

# 1. Convert bytes into readable units
def human_size(num_bytes):

    if num_bytes < 1024:
        return f"{num_bytes} B"

    elif num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.1f} KB"

    elif num_bytes < 1024 ** 3:
        return f"{num_bytes / (1024 ** 2):.1f} MB"

    else:
        return f"{num_bytes / (1024 ** 3):.1f} GB"

# 2. Check disk usage
def disk_usage(path):

    total, used, free = shutil.disk_usage(path)

    return total, used, free

# 3. Calculate total folder size
def folder_size(path):

    total_size = 0

    for root, dirs, files in os.walk(path):

        for name in files:

            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)

            except (PermissionError, OSError):
                continue

    return total_size

# 4. Find the largest files
def largest_files(path, n):

    file_list = []

    for root, dirs, files in os.walk(path):

        for name in files:

            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))

            except (PermissionError, OSError):
                continue

    file_list.sort(reverse=True)

    return file_list[:n]

# 5. Count files by extension
def count_extensions(path):

    extension_count = {}

    for root, dirs, files in os.walk(path):

        for name in files:

            extension = os.path.splitext(name)[1].lower()

            if extension == "":
                extension = "No Extension"

            extension_count[extension] = extension_count.get(extension, 0) + 1

    return extension_count

# 6. Generate computer health report
def generate_report(path):

    total, used, free = disk_usage(path)

    size = folder_size(path)

    biggest = largest_files(path, 5)

    current_time = datetime.now()

    print("\n====================================")
    print("       COMPUTER HEALTH REPORT")
    print("====================================")

    print("Date & Time:", current_time.strftime("%d-%m-%Y %H:%M:%S"))

    print("\nDISK INFORMATION")
    print("Total Space:", human_size(total))
    print("Used Space:", human_size(used))
    print("Free Space:", human_size(free))

    print("\nFOLDER INFORMATION")
    print("Folder:", path)
    print("Folder Size:", human_size(size))

    print("\nTOP 5 LARGEST FILES")

    if biggest:
        for i, (file_size, filepath) in enumerate(biggest, start=1):
            print(f"{i}. {os.path.basename(filepath)} - {human_size(file_size)}")
            print("   Location:", filepath)
    else:
        print("No accessible files found.")

    print("\nFILE TYPE SUMMARY")
    extensions = count_extensions(path)
    for ext, count in sorted(extensions.items()):
        print(f"{ext}: {count} files")
        
    print("\n====================================")

# 7. Save summary to log file
def save_log(free, total, size):

    free_percent = (free / total) * 100

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    with open("health_log.txt", "a") as file:

        file.write(
            f"{current_time} | Free Disk: {free_percent:.1f}% | Folder Size: {human_size(size)}\n"
        )

# 8. Main program
def main():

    path = input(
        "Enter folder path to scan (Press Enter for Downloads): "
    ).strip()

    if path == "":
        path = os.path.join(os.path.expanduser("~"), "Downloads")

    if not os.path.isdir(path):
        print("\nSorry! The folder does not exist.")
        print("Please enter a valid folder path.")
        return

    try:
        generate_report(path)

        total, used, free = disk_usage(path)
        size = folder_size(path)

        save_log(free, total, size)

        print("\nReport saved successfully in health_log.txt!")

    except OSError as error:
        print("\nUnable to complete the report:", error)

# Start the program
if __name__ == "__main__":
    main()

