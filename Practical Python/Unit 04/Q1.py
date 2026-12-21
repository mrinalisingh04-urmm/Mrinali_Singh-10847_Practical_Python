
# Q4.1 MULTI-FILE LOG ANALYZER & REPORT GENERATOR

from collections import Counter
from datetime import datetime
import re

# STEP 1: GENERATE SAMPLE SERVER LOG FILE

log_data = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:01:00 INFO User login successful",
    "2026-12-20 09:02:00 WARNING High memory usage detected",
    "2026-12-20 09:03:00 ERROR Database connection failed",
    "2026-12-20 09:04:00 INFO Server running normally",
    "2026-12-20 09:05:00 INFO User login successful",
    "2026-12-20 09:06:00 WARNING CPU usage is high",
    "2026-12-20 09:07:00 ERROR File not found",
    "2026-12-20 09:08:00 INFO Backup completed",
    "2026-12-20 09:09:00 INFO Server running normally",
    "2026-12-20 09:10:00 WARNING Disk space is low",
    "2026-12-20 09:11:00 ERROR Network connection failed",
    "2026-12-20 09:12:00 INFO User logout successful",
    "2026-12-20 09:13:00 INFO Backup completed",
    "2026-12-20 09:14:00 WARNING High memory usage detected",
    "2026-12-20 09:15:00 ERROR Database connection failed",
    "2026-12-20 09:16:00 INFO Server started successfully",
    "2026-12-20 09:17:00 INFO User login successful",
    "2026-12-20 09:18:00 WARNING CPU usage is high",
    "2026-12-20 09:19:00 ERROR File not found"
]

# Write mode
with open("server.log", "w") as file:
    for line in log_data:
        file.write(line + "\n")

print("Sample server.log file created successfully!")


# STEP 2: READ AND ANALYZE LOG FILE

total_lines = 0
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_frequency = Counter()

# Read mode
with open("server.log", "r") as file:

    for line in file:

        total_lines += 1
        total_words += len(line.split())
        total_characters += len(line)

        words = re.findall(r"[A-Za-z]+", line.lower())
        word_frequency.update(words)

        if " INFO " in line:
            severity_count["INFO"] += 1

        elif " WARNING " in line:
            severity_count["WARNING"] += 1

        elif " ERROR " in line:
            severity_count["ERROR"] += 1


# STEP 3: DISPLAY ANALYSIS

print("\n===== LOG ANALYSIS REPORT =====")

print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)

print("\nSeverity Count:")

for severity, count in severity_count.items():
    print(severity, ":", count)

print("\nTop 5 Most Frequent Words:")

top_words = word_frequency.most_common(5)

for word, count in top_words:
    print(word, ":", count)


# STEP 4: WRITE FORMATTED REPORT

with open("report.txt", "w") as file:

    file.write("===== SERVER LOG ANALYSIS REPORT =====\n\n")

    file.write("Total Lines: " + str(total_lines) + "\n")
    file.write("Total Words: " + str(total_words) + "\n")
    file.write("Total Characters: " + str(total_characters) + "\n")

    file.write("\nSeverity Count:\n")

    for severity, count in severity_count.items():
        file.write(severity + ": " + str(count) + "\n")

    file.write("\nTop 5 Most Frequent Words:\n")

    for word, count in top_words:
        file.write(word + ": " + str(count) + "\n")

print("\nReport saved to report.txt")


# STEP 5: APPEND EXECUTION TIMESTAMP

with open("audit.txt", "a") as file:

    file.write(
        "Program executed at: "
        + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        + "\n"
    )

print("Execution timestamp added to audit.txt")

print("\nAll operations completed successfully!")
