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
    
    if summary["total"] > 0:
        summary["ERROR_pct"] = round((summary["ERROR"] / summary["total"]) * 100, 2)
        summary["WARNING_pct"] = round((summary["WARNING"] / summary["total"]) * 100, 2)
        summary["INFO_pct"] = round((summary["INFO"] / summary["total"]) * 100, 2)
    else:
        summary["ERROR_pct"] = 0
        summary["WARNING_pct"] = 0
        summary["INFO_pct"] = 0
    
    error_counts = {}

    for error in summary["errors"]:
        error_counts[error] = error_counts.get(error, 0) + 1

    if error_counts:
        most_frequent_error = max(error_counts, key=error_counts.get)
        summary["top_error"] = (most_frequent_error, error_counts[most_frequent_error])
    else:
        summary["top_error"] = None
        
    return summary