
import csv

# Allowed severity values
allowed_severity = ["low", "medium", "high"]

# TEST 1: Normal input
print("\nTEST 1 - Normal Input")

with open("practice-data.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

if len(rows) == 24:
    print("PASS: CSV loaded successfully. 24 records found.")
else:
    print("FAIL: Record count is incorrect.")


# TEST 2: Missing input
print("\nTEST 2 - Missing Input")

try:
    with open("missing-file.csv", "r") as file:
        reader = csv.DictReader(file)
        list(reader)

except FileNotFoundError:
    print("PASS: Missing file detected correctly.")


# TEST 3: Constraint violation
print("\nTEST 3 - Constraint Violation")

synthetic_row = {
    "event_id": "TEST-001",
    "severity": "critical"
}

if synthetic_row["severity"] not in allowed_severity:
    print("PASS: Invalid severity 'critical' rejected.")
else:
    print("FAIL: Invalid severity accepted.")
