from pathlib import Path
from collections import Counter
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_LOG = BASE_DIR / "logs" / "application.log"
DEFAULT_REPORT = BASE_DIR / "reports" / "summary_report.txt"

def analyze_log(log_path=DEFAULT_LOG):
    """Count log levels in a text log file."""
    counts = Counter()
    total_lines = 0

    path = Path(log_path)
    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            total_lines += 1
            # Expected format: timestamp LEVEL message
            parts = line.split(maxsplit=3)
            if len(parts) >= 3:
                level = parts[2].upper()
                if level in {"INFO", "WARNING", "ERROR", "DEBUG", "CRITICAL"}:
                    counts[level] += 1
                else:
                    counts["UNKNOWN"] += 1
            else:
                counts["UNKNOWN"] += 1

    return total_lines, counts

def write_report(total_lines, counts, report_path=DEFAULT_REPORT):
    """Write a readable summary report."""
    path = Path(report_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as report:
        report.write("APPLICATION LOG ANALYSIS REPORT\n")
        report.write("=" * 32 + "\n")
        report.write(f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S}\n")
        report.write(f"Total log entries: {total_lines}\n\n")
        report.write("Entries by level:\n")
        for level in ("INFO", "DEBUG", "WARNING", "ERROR", "CRITICAL", "UNKNOWN"):
            report.write(f"{level}: {counts.get(level, 0)}\n")

    return path

def main():
    try:
        total, counts = analyze_log()
        report = write_report(total, counts)
        print("Log analysis completed successfully!")
        print(f"Total entries: {total}")
        for level in ("INFO", "DEBUG", "WARNING", "ERROR", "CRITICAL", "UNKNOWN"):
            print(f"{level}: {counts.get(level, 0)}")
        print(f"\nReport saved to: {report.relative_to(BASE_DIR)}")
    except FileNotFoundError as error:
        print(f"ERROR: {error}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
