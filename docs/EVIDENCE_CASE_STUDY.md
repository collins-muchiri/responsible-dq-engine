# Responsible Data Quality Engine: preventing invalid field-data releases

**Research case study | 1 January 2027 | Muchiri Collins Kamama**

**Evidence status:** Executed actual engine on synthetic fixtures (v0.1.0). Independent portfolio work; no institutional endorsement or measured client benefit is implied.

## Research question

Can repeatable, severity-ranked survey-export and form checks detect known defects and prevent a high-risk dataset from passing a release gate, without exposing raw identifiers?

## Problem and significance

MEAL teams often receive duplicate submissions, incomplete fields and poorly configured forms. Manual checking varies by analyst and may expose sensitive data in the review itself.

## Methodology and comparison

Use the committed synthetic demo, run the actual Python CLI twice with identical inputs and different gate thresholds, inspect the machine-readable report, and compare the severity totals to their sum. The independent variable is the release threshold; the outcome is the exit code and finding distribution. No real records or network service is involved.

## Architecture and design decisions

Synthetic CSV and XLSForm -> data scanner (R01–R14) and form scanner -> severity-ranked findings -> masked HTML/JSON report -> exit-code release gate. The report adds remediation estimates, not measured labour.

## Reproducible experiment

Clone this repository, check out the commit containing this case study, use a clean Python 3.10+ environment, and run from the repository root. Python 3.11/3.12 or later compatible dependencies are recommended; the local SDG run used pandas 2.2.3 and the DQ run used openpyxl 3.1.5. All data used here are fictional. 

```bash
python -m pip install -e .
python docs/evidence_experiment.py
```

See [experiment source](evidence_experiment.py). Capture the output, dependency versions and commit SHA. Compare the JSON values with the baseline below; differences require investigation, not silent updating.

## Results and interpretation

34 findings: 8 low, 16 medium, 6 high and 4 critical. High gate returned exit 1; disabled gate returned 0. The engine estimated 124.5 hours and KES 311,250 at KES 2,500/h; these are modelled estimates, not bills or savings.

Observed output, executed locally on 1 January 2027:

```json
{
  "critical": 4,
  "estimated_hours": 124.5,
  "estimated_kes": 311250,
  "findings": 34,
  "high": 6,
  "high_gate_exit": 1,
  "low": 8,
  "medium": 16
}
```

## Limitations and ethical boundaries

The demo intentionally triggers rules; it cannot estimate sensitivity or specificity on real surveys. A count of findings is not a count of distinct people or defects. Privacy and legal-risk mappings require expert review, and masking does not prove anonymisation. No client outcome or compliance certification is claimed.

## Improvement tracking

Create a labelled synthetic defect corpus with independent reviewer agreement; measure precision, recall and false positives per rule. Then compare analyst review times on matched batches, tracking critical findings resolved before release and false-negative review exceptions.

| ID | Indicator | Baseline (2027-01-01) | Proposed acceptance target | Next action |
|---|---|---|---|---|
| DQ-01 | High-risk gate exit | 1 (actual CLI) | 1 for all critical-seeded fixtures | Add regression fixtures |
| DQ-02 | Rule-level recall | Not measured | Agree threshold with data steward | Label independent corpus |
| DQ-03 | Median review minutes per 100 rows | Not measured | Compare matched manual vs tool batches | Time and record review sessions |

Maintain an evidence register for each change: issue ID, hypothesis, input fixture/version, commit SHA, baseline, proposed target, observed retest, delta, pass/fail, reviewer, evidence link, date and next decision. For missing baselines record “not measured,” never zero. Keep the baseline fixed until the change is assessed. Review each release and after an approved pilot; do not present targets as achieved outcomes.

## References and traceability

- [WHO data quality desk review](https://www.who.int/publications/i/item/9789240047389)
- [Engine CLI](../src/rdqe/cli.py)
- [CI](../.github/workflows/ci.yml)
- [Repository README](../README.md)

The experiment is deliberately small and free to run. A reproducible synthetic result demonstrates a specific technical property, not an independently audited operational outcome.
