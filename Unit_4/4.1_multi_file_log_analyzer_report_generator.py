# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter
import re

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Database connection restored",
    "2026-12-01 09:25:00 INFO Request processed successfully",
    "2026-12-01 09:30:00 WARNING Disk space is low",
    "2026-12-01 09:35:00 INFO Backup started",
    "2026-12-01 09:40:00 INFO Backup completed",
    "2026-12-01 09:45:00 ERROR File permission denied",
    "2026-12-01 09:50:00 INFO User logout completed",
    "2026-12-01 09:55:00 WARNING Slow network detected",
    "2026-12-01 10:00:00 INFO Server health check passed",
    "2026-12-01 10:05:00 INFO Request processed successfully",
    "2026-12-01 10:10:00 ERROR Service unavailable",
    "2026-12-01 10:15:00 INFO Service restarted",
    "2026-12-01 10:20:00 WARNING CPU usage is high",
    "2026-12-01 10:25:00 INFO Scheduled task completed",
    "2026-12-01 10:30:00 INFO Server running normally",
    "2026-12-01 10:35:00 ERROR Authentication failed"
]

# Write mode: create a sample log containing 20 lines.
with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(log_lines) + "\n")

# Read mode: analyze the log.
with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r"\b[\w'-]+\b", content.lower())
severity_count = Counter()

for line in lines:
    for level in ("INFO", "WARNING", "ERROR"):
        if re.search(r"\b" + level + r"\b", line):
            severity_count[level] += 1
            break

top_words = Counter(words).most_common(5)
report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 35,
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(content)}",
    "",
    "Severity counts:"
]
for level in ("INFO", "WARNING", "ERROR"):
    report.append(f"{level}: {severity_count[level]}")

report.extend(["", "Top 5 frequent words:"])
for word, count in top_words:
    report.append(f"{word}: {count}")

# Write mode: save formatted report.
with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# Append mode: add an audit timestamp.
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("\nFiles created: server.log, report.txt, audit.txt")
