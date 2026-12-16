# Automated Log File Analyzer (Python + DevOps)

A beginner-friendly Python project that reads an application log file, counts entries by severity (INFO, DEBUG, WARNING, ERROR, CRITICAL), and creates a text summary report.

## Why this is a DevOps project

DevOps engineers use scripts like this to automate operational tasks, inspect application logs, and identify issues. This project also includes a GitHub Actions workflow that runs unit tests automatically whenever code is pushed or a pull request is opened against `main`.

## Requirements

- Python 3.9 or newer
- VS Code (recommended)
- Git and a GitHub account (for the CI part)

No external Python packages are required.

## Run locally

Open a terminal in this project folder:

```bash
python log_analyzer.py
```

The script reads `logs/application.log`, prints a count of each log level, and creates `reports/summary_report.txt`.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Example output

```text
Log analysis completed successfully!
Total entries: 8
INFO: 3
DEBUG: 1
WARNING: 1
ERROR: 2
CRITICAL: 1
UNKNOWN: 0

Report saved to: reports/summary_report.txt
```

## GitHub Actions CI setup

1. Create a new GitHub repository named `Python-Log-Analyzer`.
2. Upload or push all project files to the repository's `main` branch.
3. Open the **Actions** tab on GitHub.
4. The `Python Log Analyzer CI` workflow runs the unit tests and then runs the analyzer.
5. Open the latest workflow run to see whether it passed.

## Suggested next improvements

- Accept a log file path from the command line.
- Filter and save only ERROR and CRITICAL entries.
- Add email or chat alerts when critical errors are found.
- Run the script on a schedule using cron or Windows Task Scheduler.

## Project flow

Application log file -> Python analyzer -> Count log levels -> Generate report -> GitHub Actions runs tests automatically
