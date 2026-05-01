def analyze_logs(logs):
    summary = {
        "total": len(logs),
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "errors": []
    }

    for log in logs:
        level = log["level"]

        if level in summary:
            summary[level] += 1

        if level == "ERROR":
            summary["errors"].append(log["message"])

    return summary