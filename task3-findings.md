
# Task 3 – Defensive Findings Report

## 1. Project
Review Intentionally Vulnerable Lab

## 2. Dataset Overview
- Input: practice-data.csv
- Total records: 24
- Total fields: 6
- Data type: Synthetic practice event logs

## 3. Analysis Summary

### Severity
- High: 10
- Medium: 4
- Low: 10

### Event Types
- Access Denied: 8
- Configuration Change: 11
- Login: 5

### Decisions
- Allow: 7
- Deny: 5
- Review: 12

## 4. Defensive Findings

### Finding 1
- Event ID: EVENT-0001
- Asset: LAB-02
- Event Type: access_denied
- Decision: allow

Observation: An access_denied event is associated with an allow decision.

Recommendation: Review the event classification and decision mapping in the authorized lab.

### Finding 2
- Event ID: EVENT-0024
- Asset: LAB-01
- Event Type: access_denied
- Decision: allow

Observation: An access_denied event is associated with an allow decision.

Recommendation: Verify the event processing and access decision logic.

## 5. Validation
- T01: Normal input – PASS
- T02: Missing input – PASS
- T03: Constraint violation – PASS

Evidence: evidence/validation-log.txt

## 6. Assumptions and Limitations
- All supplied records are fictional practice data.
- The event meanings are interpreted using the supplied data dictionary.
- These observations are not confirmed vulnerabilities.
- No real accounts or production systems were accessed.
- Further configuration evidence is required to confirm security weaknesses.

## 7. Conclusion
The dataset was successfully loaded, analysed and validated.

Two records were identified for further defensive review.

All three validation tests passed.
