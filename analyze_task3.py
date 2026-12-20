
import csv
from collections import Counter

# Read the original dataset
with open("practice-data.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("TASK 3 - DEFENSIVE DATA ANALYSIS")
print("--------------------------------")

# Total records
print("\nTotal records:", len(rows))

# Severity analysis
print("\n1. Severity Summary")
severity_count = Counter(row["severity"] for row in rows)

for severity, count in severity_count.items():
    print(severity, ":", count)

# Event type analysis
print("\n2. Event Type Summary")
event_count = Counter(row["event_type"] for row in rows)

for event, count in event_count.items():
    print(event, ":", count)

# Decision analysis
print("\n3. Decision Summary")
decision_count = Counter(row["decision"] for row in rows)

for decision, count in decision_count.items():
    print(decision, ":", count)

# Identify unusual combinations
print("\n4. Records for Further Review")

for row in rows:
    if row["event_type"] == "access_denied" and row["decision"] == "allow":
        print(
            row["event_id"],
            "- Asset:", row["asset"],
            "- Event:", row["event_type"],
            "- Decision:", row["decision"]
        )

print("\nAnalysis completed.")
