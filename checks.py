import os
import shutil
# Parent Class
class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed"
        }

# 1. Disk Space Check
class DiskSpaceCheck(Check):
    def __init__(self, min_free_percent):
        super().__init__("Disk Space Check")
        self.min_free_percent = min_free_percent

    def run(self):
        disk = shutil.disk_usage(os.path.expanduser("~"))

        free_percent = (disk.free / disk.total) * 100

        if free_percent < self.min_free_percent:
            status = "FAIL"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Free disk space: {free_percent:.2f}%"
        }

# 2. Folder Size Check
class FolderSizeCheck(Check):
    def __init__(self, folder, max_folder_mb):
        super().__init__("Folder Size Check")
        self.folder = folder
        self.max_folder_mb = max_folder_mb

    def run(self):
        if not os.path.isdir(self.folder):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": f"Folder not found: {self.folder}"
            }

        total_size = 0

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)
                try:
                    total_size += os.path.getsize(path)
                except OSError:
                    continue

        size_mb = total_size / (1024 * 1024)

        if size_mb > self.max_folder_mb:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {size_mb:.2f} MB"
        }

# 3. Large File Check
class LargeFileCheck(Check):
    def __init__(self, folder, max_file_mb):
        super().__init__("Large File Check")
        self.folder = folder
        self.max_file_mb = max_file_mb

    def run(self):
        if not os.path.isdir(self.folder):
            return {
                "name": self.name,
                "status": "FAIL",
                "detail": f"Folder not found: {self.folder}"
            }

        large_files = []

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)
                try:
                    size_mb = os.path.getsize(path) / (1024 * 1024)

                    if size_mb > self.max_file_mb:
                        large_files.append(file)

                except OSError:
                    continue

        status = "WARN" if large_files else "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Large files found: {len(large_files)}"
        }
