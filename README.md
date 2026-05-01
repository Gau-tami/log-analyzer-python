# Log Analyzer (Python CLI)

## Overview

A command-line log analysis tool built with Python that parses log files, extracts structured data, and generates meaningful summaries.

---

## Features

* Parse log files using regex(regular expressions)
* Extract timestamp, log level, and message
* Filter logs by level (INFO, WARNING, ERROR)
* Generate summary statistics with percentage distribution
* Identify most frequent error message (pattern detection)
* Display structured and formatted analysis report
* Handles invalid files and input errors

---

## Project Structure

log_analyzer/
│
├── main.py        # CLI and integration
├── parser.py      # Log parsing logic
├── analyzer.py    # Data analysis
├── sample.log     # Sample input file
└── README.md

---

## How It Works

### Parsing

Uses regular expressions to extract:

* Timestamp
* Log level
* Message

---

### Analysis

Generates:

* Total log count
* Count of each log level
* Error message extraction

---

## Example Output

--- Log Summary ---
Total Logs: 6
INFO: 2
WARNING: 2
ERROR: 2

Error Messages:

1. Failed to connect to database
2. Timeout occurred

---

## Concepts Demonstrated

* Regular Expressions (Regex)
* File Handling
* Data Processing
* Modular Code Design
* Error Handling

---

## Future Improvements

* Export results to CSV
* Real-time log monitoring
* Visualization dashboard

---

## Author

[Your Name]
