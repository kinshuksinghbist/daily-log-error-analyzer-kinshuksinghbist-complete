from pathlib import Path
import re
from datetime import datetime


def count_error_lines(log_path: str) -> int:
    path = Path(log_path)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    count = 0
    for line in lines:
        if "ERROR" in line:
            count += 1
    return count

def get_daily_errors(log_path: str) -> dict:
    error_counts = {}
    # Regex to match the expected log format: YYYY-MM-DD HH:MM:SS - LEVEL - message
    log_pattern = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - ([A-Z]+) - .+$")

    with open(log_path, 'r') as file:
        for line in file:
            match = log_pattern.match(line.strip())
            if not match:
                continue  # Skip gracefully if parsing fails
            
            datetime_str = match.group(1)
            level = match.group(2)

            if level == "ERROR":
                dt_obj = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M:%S")
                date_str = dt_obj.strftime("%Y-%m-%d")
                error_counts[date_str] = error_counts.get(date_str, 0) + 1

    return dict(sorted(error_counts.items()))
