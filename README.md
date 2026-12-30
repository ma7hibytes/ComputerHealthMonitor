# Computer Health Monitor

A Python-based system monitoring tool that checks computer health by monitoring disk space, folder size and large files.

This project was developed in two stages as part of Python Development practice.

## Features

### Week 1
- Checks total, used and free disk space.
- Calculates folder size.
- Identifies the largest files.
- Displays readable file sizes.
- Counts files by extension.
- Saves a summary to health_log.txt.
- Handles invalid folder paths.

### Week 2
- Disk space monitoring using classes.
- Folder size monitoring.
- Large file detection.
- Configurable thresholds using JSON.
- OK, WARN and FAIL status reporting.
- Colour-coded terminal output.
- Automatic monitoring history.
- Failure summary report.
- Keeps only the latest 50 monitoring runs.

## Technologies Used

- Python 3
- Object-Oriented Programming
- JSON
- os module
- shutil module
- datetime module
- argparse module

## Project Structure

ComputerHealthMonitor/
|
├── monitor.py
├── checks.py
├── config.py
├── config.json
├── main.py
├── history.json
├── health_log.txt
└── README.md

## How to Run

### Week 1

python monitor.py

### Week 2

python main.py

### View Failure Summary

python main.py --summary

## Configuration

Monitoring settings can be changed in config.json:

- min_free_percent
- max_folder_mb
- max_file_mb
- folders

Users can modify thresholds without changing Python code.

## Monitoring Status

- OK: System condition is within limits.
- WARN: A configured threshold has been crossed.
- FAIL: A critical condition or missing folder is detected.

## Learning Outcomes

- Python functions and classes
- Inheritance and object-oriented programming
- JSON file handling
- Modular programming
- Exception handling
- System monitoring
- Git and GitHub

## Author

Mahi Kushwah
B.Tech Computer Science Engineering Student
Python Development Internship
