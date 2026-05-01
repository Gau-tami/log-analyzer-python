import re   #regular expressions to extract structured data from text.

def parse_logs(file_path):
    parsed_logs = []

    try:
        with open(file_path, "r") as file:
            for line in file:
                line = line.strip()
                pattern = r"^(.*?)\s+(INFO|WARNING|ERROR)\s+(.*)$"
                match = re.match(pattern, line)

                if match:
                    timestamp, level, message = match.groups()

                    parsed_logs.append({
                        "timestamp": timestamp,
                        "level": level,
                        "message": message
                    })

    except FileNotFoundError:
        print("Error: File not found.")
        return []

    except Exception as e:
        print(f"Unexpected error: {e}")
        return []

    return parsed_logs