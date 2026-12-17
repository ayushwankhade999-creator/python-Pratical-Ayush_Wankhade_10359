# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import random
import re
from collections import Counter
from datetime import datetime, timedelta

LOG, REPORT, AUDIT = "server.log", "report.txt", "audit.txt"

MESSAGES = {
    "INFO": ["User login successful", "Request processed successfully", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Memory usage above threshold"],
    "ERROR": ["Database connection failed", "Request timeout", "Null pointer exception in service"],
}


def generate_log(path, lines=24):
    random.seed(7)
    t = datetime(2026, 12, 1, 9, 0, 0)
    with open(path, "w") as f:                       # write mode
        for _ in range(lines):
            level = random.choice(["INFO", "INFO", "INFO", "WARNING", "ERROR"])
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")
            t += timedelta(minutes=random.randint(1, 15))


def analyze(path):
    lines = words = chars = 0
    levels = Counter()
    msg_words = Counter()
    with open(path, "r") as f:                       # read mode
        for line in f:
            lines += 1
            words += len(line.split())
            chars += len(line)
            parts = line.split(maxsplit=3)
            levels[parts[2]] += 1
            msg_words.update(re.findall(r"[a-z]+", parts[3].lower()))
    return lines, words, chars, levels, msg_words.most_common(5)


def write_report(path, lines, words, chars, levels, top):
    with open(path, "w") as f:
        f.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 32 + "\n")
        f.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 frequent words (messages):\n")
        for i, (w, c) in enumerate(top, 1):
            f.write(f"  {i}. {w:<12} {c}\n")


if __name__ == "__main__":
    generate_log(LOG)
    result = analyze(LOG)
    write_report(REPORT, *result)
    with open(AUDIT, "a") as f:                      # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    with open(REPORT) as f:
        print(f.read())
    print(f"Files created: {LOG}, {REPORT}, {AUDIT}")
