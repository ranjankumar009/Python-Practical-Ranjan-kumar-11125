# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

SAMPLE_LINES = [
    "2026-12-01 08:00:01 INFO Server started on port 8080",
    "2026-12-01 08:00:05 INFO Database connection established",
    "2026-12-01 08:01:12 INFO User login successful for user admin",
    "2026-12-01 08:03:45 WARNING High memory usage detected on server",
    "2026-12-01 08:05:10 INFO Request processed successfully for user admin",
    "2026-12-01 08:07:33 ERROR Database timeout while processing request",
    "2026-12-01 08:08:02 INFO Retrying database connection",
    "2026-12-01 08:08:09 INFO Database connection established",
    "2026-12-01 08:10:41 WARNING Slow response time detected on server",
    "2026-12-01 08:12:15 INFO User login successful for user guest",
    "2026-12-01 08:15:27 ERROR Failed to load configuration file",
    "2026-12-01 08:16:00 INFO Configuration reloaded successfully",
    "2026-12-01 08:18:44 WARNING Disk space low on server",
    "2026-12-01 08:20:30 INFO Request processed successfully for user guest",
    "2026-12-01 08:22:18 ERROR Unauthorized access attempt detected",
    "2026-12-01 08:23:55 INFO User logout successful for user guest",
    "2026-12-01 08:25:12 WARNING High memory usage detected on server",
    "2026-12-01 08:27:39 INFO Backup process started",
    "2026-12-01 08:30:02 INFO Backup process completed successfully",
    "2026-12-01 08:32:50 ERROR Database timeout while processing request",
    "2026-12-01 08:35:14 INFO Server health check passed",
    "2026-12-01 08:40:00 INFO Server shutdown initiated",
]


def create_log():
    with open(LOG_FILE, "w") as f:                      # write mode
        f.write("\n".join(SAMPLE_LINES) + "\n")


def analyze():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(LOG_FILE, "r") as f:                      # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())
            for lvl in ("INFO", "WARNING", "ERROR"):
                if f" {lvl} " in line:
                    levels[lvl] += 1
            for w in re.findall(r"[A-Za-z]+", line):
                if w not in ("INFO", "WARNING", "ERROR"):
                    words[w.lower()] += 1
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def write_report(lines, words, chars, levels, top5):
    with open(REPORT_FILE, "w") as f:                   # write mode
        f.write("=" * 45 + "\n")
        f.write("          SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 45 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words:\n")
        for rank, (w, c) in enumerate(top5, 1):
            f.write(f"  {rank}. {w:<12} {c}\n")


def append_audit():
    with open(AUDIT_FILE, "a") as f:                    # append mode
        f.write(f"Log analysis executed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")


def main():
    create_log()
    lines, words, chars, levels, top5 = analyze()
    write_report(lines, words, chars, levels, top5)
    append_audit()
    with open(REPORT_FILE) as f:
        print(f.read())
    print("Files generated: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
