# Name        : Pulkit Aryan Singh
# Roll Number : RU-25-11058
# Unit        : 4
# Question    : 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

# keep all files in the same folder as this script
FOLDER = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(FOLDER, "server.log")
REPORT_FILE = os.path.join(FOLDER, "report.txt")
AUDIT_FILE = os.path.join(FOLDER, "audit.txt")

LOG_ENTRIES = [
    ("09:00:01", "INFO", "Server started successfully"),
    ("09:00:05", "INFO", "Database connection established"),
    ("09:02:11", "INFO", "User login successful for admin"),
    ("09:05:42", "WARNING", "High memory usage detected on server"),
    ("09:07:13", "INFO", "User requested dashboard page"),
    ("09:10:27", "ERROR", "Database connection timeout"),
    ("09:10:30", "INFO", "Retrying database connection"),
    ("09:10:34", "INFO", "Database connection established"),
    ("09:15:02", "WARNING", "Disk space running low on server"),
    ("09:18:45", "INFO", "User login successful for student"),
    ("09:21:09", "ERROR", "File not found while loading user profile"),
    ("09:25:33", "INFO", "Backup process started"),
    ("09:31:50", "INFO", "Backup process completed successfully"),
    ("09:40:12", "WARNING", "Multiple failed login attempts by user guest"),
    ("09:41:00", "ERROR", "User account locked after failed login"),
    ("09:45:26", "INFO", "Cache cleared by admin"),
    ("09:52:18", "WARNING", "CPU usage above threshold on server"),
    ("10:00:00", "INFO", "Scheduled health check passed"),
    ("10:04:37", "ERROR", "Payment service connection refused"),
    ("10:05:01", "INFO", "Payment service connection restored"),
    ("10:12:44", "INFO", "User logout for admin"),
    ("10:20:15", "WARNING", "Slow response from database server"),
    ("10:28:39", "ERROR", "Unable to send email to user"),
    ("10:30:00", "INFO", "Server health report generated"),
]


def create_log():
    with open(LOG_FILE, "w", encoding="utf-8") as file:          # write mode
        for time, level, message in LOG_ENTRIES:
            file.write(f"2026-12-17 {time} {level} {message}\n")


def analyse_log():
    lines = words = characters = 0
    levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    word_counts = Counter()

    with open(LOG_FILE, "r", encoding="utf-8") as file:          # read mode
        for line in file:
            lines += 1
            words += len(line.split())
            characters += len(line)
            parts = line.split(maxsplit=3)      # date, time, level, message
            if len(parts) == 4:
                level, message = parts[2], parts[3]
                if level in levels:
                    levels[level] += 1
                word_counts.update(re.findall(r"[a-z]+", message.lower()))

    return lines, words, characters, levels, word_counts.most_common(5)


def build_report(lines, words, characters, levels, top_words):
    report = [
        "=" * 40,
        "SERVER LOG ANALYSIS REPORT".center(40),
        "=" * 40,
        f"Total lines      : {lines}",
        f"Total words      : {words}",
        f"Total characters : {characters}",
        "",
        "Severity levels:",
    ]
    report += [f"  {level:<8}: {count}" for level, count in levels.items()]
    report += ["", "Top 5 most frequent words in messages:"]
    report += [f"  {rank}. {word:<12}{count}" for rank, (word, count) in enumerate(top_words, 1)]
    return "\n".join(report) + "\n"


def main():
    create_log()
    lines, words, characters, levels, top_words = analyse_log()
    report = build_report(lines, words, characters, levels, top_words)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    with open(AUDIT_FILE, "a", encoding="utf-8") as file:        # append mode
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} - Analysed server.log ({lines} lines), report.txt written\n")

    print(report)
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
