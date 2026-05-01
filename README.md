# Log Analyzer (Python CLI)

## Overview

A command-line log analysis tool built using Python to parse log files, extract structured information, and generate analytical reports. The application supports log filtering, statistical summaries, and error pattern analysis.

---

## Features

* Parse log files using regular expressions (regex)
* Extract structured data (timestamp, log level, message)
* Filter logs by severity (INFO, WARNING, ERROR, ALL)
* Generate summary statistics with percentage distribution
* Identify most frequent error messages using frequency analysis
* Handle invalid file paths and incorrect inputs gracefully

---

## Project Structure

```id="la_struct"
log_analyzer/
│
├── main.py        # CLI interface and orchestration
├── parser.py      # Log parsing using regex
├── analyzer.py    # Data analysis and reporting
├── sample.log     # Sample input file
└── README.md
```

---

## How It Works

### Parsing

* Uses regular expressions to extract:

  * Timestamp
  * Log level
  * Message

---

### Analysis

Generates:

* Total log count
* Count of each log level
* Percentage distribution of logs
* Most frequent error message

---

## Example Output

```id="la_output"
===== LOG ANALYSIS REPORT =====
Total Entries: 6
Errors: 2 (33.33%)
Warnings: 2 (33.33%)
Info: 2 (33.33%)

Top Error:
Timeout occurred (2 occurrences)
```

---

## Concepts Demonstrated

* Regular Expressions (Regex)
* File Handling
* Data Processing and Analysis
* Modular Code Design
* Input Validation and Error Handling

---

## Future Improvements

* Export results to CSV
* Real-time log monitoring
* Visualization dashboard

---

## Author

Gautami Poojari
