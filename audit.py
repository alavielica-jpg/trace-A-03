
import sys
from pathlib import Path
from collections import Counter
from datetime import datetime


def iter_log_lines(log_dir):
    """Read all log files recursively."""
    for path in Path(log_dir).rglob("*.log"):
        try:
            with path.open("r", encoding="utf-8", errors="replace") as f:
                for line_no, line in enumerate(f, start=1):
                    yield path, line_no, line.rstrip("\r\n")
        except OSError as e:
            print(f"Error reading {path}: {e}", file=sys.stderr)


def parse_line(raw_line):
    """Return fields if a nonempty line contains exactly five fields."""
    if not raw_line.strip():
        return None

    fields = [field.strip() for field in raw_line.split("|")]

    if len(fields) != 5:
        return None

    return fields


def count_log_files(log_dir):
    """Count all .log files recursively."""
    return sum(1 for _ in Path(log_dir).rglob("*.log"))


def count_healthy_5xx(log_dir):
    """Count valid requests with HTTP status codes from 500 to 599."""
    count = 0

    for path, line_no, line in iter_log_lines(log_dir):
        fields = parse_line(line)

        if fields is None:
            continue

        status = fields[3]

        try:
            status = int(status.translate(
                str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
            ))
        except ValueError:
            continue

        if 500 <= status <= 599:
            count += 1

    return count


def top_three_healthy_ips(log_dir):
    """Find the three most frequent IPs in valid requests."""
    ip_counts = Counter()

    for path, line_no, line in iter_log_lines(log_dir):
        fields = parse_line(line)

        if fields is None:
            continue

        ip = fields[1]
        ip_counts[ip] += 1

    return ip_counts.most_common(3)


def busiest_hour(log_dir):
    """Find the busiest hour across all valid requests and log files."""
    hour_counts = Counter()

    for path, line_no, line in iter_log_lines(log_dir):
        fields = parse_line(line)

        if fields is None:
            continue

        timestamp = fields[0]

        try:
            dt = datetime.fromisoformat(timestamp)
        except ValueError:
            continue

        hour_counts[dt.hour] += 1

    if not hour_counts:
        return None

    return hour_counts.most_common(1)[0]


def count_broken_lines(log_dir):
    """Count nonempty lines that do not contain exactly five fields."""
    count = 0

    for path, line_no, line in iter_log_lines(log_dir):
        if not line.strip():
            continue

        if len(line.split("|")) != 5:
            count += 1

    return count


def main():
    if len(sys.argv) != 2:
        print("Usage: python auditor.py <log_directory>")
        sys.exit(1)

    log_dir = Path(sys.argv[1])

    if not log_dir.is_dir():
        print(f"Error: {log_dir} is not a valid directory.")
        sys.exit(1)

    print("1. Total log files:")
    print(count_log_files(log_dir))

    print("\n2. Healthy requests with status 500-599:")
    print(count_healthy_5xx(log_dir))

    print("\n3. Top 3 IPs in healthy requests:")
    for ip, count in top_three_healthy_ips(log_dir):
        print(f"{ip}: {count}")

    print("\n4. Busiest hour:")
    result = busiest_hour(log_dir)

    if result is None:
        print("No valid requests found.")
    else:
        hour, count = result
        print(f"{hour:02d}:00 - {hour:02d}:59 ({count} requests)")

    print("\n5. Total broken requests:")
    print(count_broken_lines(log_dir))


if __name__ == "__main__":
    main()
