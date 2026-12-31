# Computer Health Monitor

A Python-based monitoring tool that checks computer health and website availability. It monitors disk space, folder size, large files, website response times and website uptime.

This project was developed in three stages as part of Python Development practice.

## Features

### Week 1 – Basic System Monitoring
- Checks total, used and free disk space.
- Calculates folder size.
- Identifies the largest files.
- Displays readable file sizes.
- Counts files by extension.
- Saves a summary to health_log.txt.
- Handles invalid folder paths.

### Week 2 – Advanced System Monitoring
- Disk space monitoring using classes.
- Folder size monitoring.
- Large file detection.
- Configurable thresholds using JSON.
- OK, WARN and FAIL status reporting.
- Colour-coded terminal output.
- Automatic monitoring history.
- Failure summary report.
- Keeps only the latest 50 monitoring runs.

### Week 3 – Website Monitoring
- Monitors multiple websites using the requests library.
- Checks website availability using HTTP GET requests.
- Measures website response time in milliseconds.
- Identifies HTTP errors such as 404 and 500.
- Handles timeout and connection errors.
- Uses request timeouts to prevent hanging.
- Saves website monitoring results in uptime.csv.
- Generates website uptime percentage reports.
- Calculates average website response time.
- Continues monitoring even when a website is unreachable.

## Technologies Used

- Python 3
- Object-Oriented Programming
- Requests
- JSON
- CSV
- os module
- shutil module
- datetime module
- argparse module
- time module

## Project Structure

ComputerHealthMonitor/
│
├── monitor.py
├── checks.py
├── config.py
├── config.json
├── main.py
├── requirements.txt
├── history.json
├── uptime.csv
├── health_log.txt
└── README.md

## Installation

Install the required dependencies:
pip install -r requirements.txt

## How to Run

### Week 1 – Basic Monitoring


python monitor.py


### Week 2 & Week 3 – Main Monitoring

python main.py


### View Failure Summary

python main.py --summary


### View Website Uptime Report

python main.py --report

## Configuration

Monitoring settings can be changed in config.json:

- min_free_percent
- max_folder_mb
- max_file_mb
- folders
- sites

Users can modify monitoring thresholds and website URLs without changing Python code.

## Monitoring Status

- **OK:** Website or system check completed successfully.
- **WARN:** A configured threshold has been crossed, or a website response is slow.
- **FAIL:** Website is unreachable, request fails, HTTP status is unsuccessful, or a critical system condition is detected.

## Website Monitoring Report

Website monitoring results are stored in uptime.csv with the following information:

- Timestamp
- Website URL
- HTTP status code
- Response time
- Monitoring status

The report calculates website uptime percentage and average response time using the saved monitoring records.

## Learning Outcomes

- Python functions and classes
- Inheritance and object-oriented programming
- JSON and CSV file handling
- Modular programming
- HTTP requests and status codes
- Network exception handling
- Response time measurement
- Website uptime monitoring
- Git and GitHub

## Author

Mahi Kushwah  
B.Tech Computer Science Engineering Student  
Python Development Internship