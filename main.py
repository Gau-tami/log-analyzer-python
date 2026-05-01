from parser import parse_logs
from analyzer import analyze_logs

def main():
    file_path = input("Enter log file path (default: sample.log): ").strip()

    if not file_path:
        file_path = "sample.log"

    logs = parse_logs(file_path)

    if not logs:
        print("No valid log entries found.")
        return

    filter_level = input("Filter logs (INFO/WARNING/ERROR/ALL): ").strip().upper()

    if filter_level not in ["INFO", "WARNING", "ERROR", "ALL"]:
        print("Invalid filter. Showing all logs.")
        filter_level = "ALL"

    if filter_level != "ALL":
        logs = [log for log in logs if log["level"] == filter_level]

    if not logs:
        print("No logs match the selected filter.")
        return

    summary = analyze_logs(logs)

    print("\n===== LOG ANALYSIS REPORT =====")
    print(f"Total Entries: {summary['total']}")

    print(f"Errors: {summary['ERROR']} ({summary['ERROR_pct']}%)")
    print(f"Warnings: {summary['WARNING']} ({summary['WARNING_pct']}%)")
    print(f"Info: {summary['INFO']} ({summary['INFO_pct']}%)")

    if summary["top_error"]:
        error_msg, count = summary["top_error"]
        print("\nTop Error:")
        print(f"{error_msg} ({count} occurrences)")

    """ if summary["errors"]:
        print("\nError Messages:")
        for i, error in enumerate(summary["errors"], 1):
            print(f"{i}. {error}") """

if __name__ == "__main__":
    main()