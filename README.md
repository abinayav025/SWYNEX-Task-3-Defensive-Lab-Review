# SWYNEX Task 3 – Review Intentionally Vulnerable Lab

## Project Description
This project reviews a fictional practice dataset and identifies unusual event patterns for defensive security review.

## Files Used
- `practice-data.csv` – Original input dataset.
- `data-dictionary.csv` – Dataset field descriptions.
- `read_task3_data.py` – Reads the CSV file.
- `analyze_task3.py` – Analyses event records.
- `validate_task3.py` – Performs validation tests.
- `task3-findings.md` – Defensive findings report.
- `defensive-analysis-output.txt` – Saved analysis results.
- `validation-template.csv` – Validation results.
- `evidence/validation-log.txt` – Validation test log.
- `evidence/validation-proof.png` – Validation screenshot.
- `evidence/analysis-proof.png` – Analysis screenshot.

## Setup
Requirements: Python 3

Run the following commands:

```bash
python read_task3_data.py
python analyze_task3.py
python validate_task3.py
```

## Findings
Two records were identified for further review:
- EVENT-0001
- EVENT-0024

Both contain an `access_denied` event with an `allow` decision.

## Validation
Three validation cases passed:
1. Normal input
2. Missing input
3. Constraint violation

## Assumptions and Limitations
- All data is fictional practice data.
- Observations are not confirmed vulnerabilities.
- The supplied dataset contains event logs, not verified system configuration settings.
- No production systems or real accounts were accessed.
- Further authorized lab configuration evidence is required to confirm security weaknesses.