# Name: Anant Vishwakarma
# ERP: RU-25-10180
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import random
import re
from collections import Counter
from datetime import datetime, timedelta

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

MESSAGES = {
    "INFO": ["User login successful", "Request served in 120ms", "Cache refreshed successfully",
             "Scheduled backup completed", "Service started"],
    "WARNING": ["Disk usage above 80 percent", "Slow response detected", "Memory usage high",
                "Retrying database connection"],
    "ERROR": ["Database connection failed", "Request timeout occurred", "Null pointer exception in module",
              "Payment gateway unreachable"],
}


def generate_log(path, lines=25):
    random.seed(42)
    t = datetime(2026, 12, 18, 9, 0, 0)
    with open(path, "w") as f:
        for _ in range(lines):
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")
            t += timedelta(seconds=random.randint(10, 300))


def analyze(path):
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(path, "r") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            parts = line.split()
            total_words += len(parts)
            if len(parts) >= 3:
                levels[parts[2]] += 1

                for w in re.findall(r"[a-zA-Z]+", " ".join(parts[3:]).lower()):
                    words[w] += 1
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def main():
    generate_log(LOG_FILE)
    lines, words, chars, levels, top5 = analyze(LOG_FILE)

    with open(REPORT_FILE, "w") as r:
        r.write("=" * 40 + "\n")
        r.write("         SERVER LOG REPORT\n")
        r.write("=" * 40 + "\n")
        r.write(f"Total lines      : {lines}\n")
        r.write(f"Total words      : {words}\n")
        r.write(f"Total characters : {chars}\n\n")
        r.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            r.write(f"  {lvl:<8}: {levels[lvl]}\n")
        r.write("\nTop 5 most frequent words (message text):\n")
        for rank, (w, c) in enumerate(top5, 1):
            r.write(f"  {rank}. {w:<12} {c}\n")

    with open(AUDIT_FILE, "a") as a:
        a.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - Report generated from {LOG_FILE}\n")

    with open(REPORT_FILE) as r:
        print(r.read())
    print(f"Files written: {LOG_FILE}, {REPORT_FILE}, {AUDIT_FILE}")


if __name__ == "__main__":
    main()