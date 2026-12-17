# 11.03 · Anomaly Detection

11 Error Detection and Intellectual Integrity · source ID TS-137

## The system

Anomaly detection flags observations or patterns departing from an expected baseline. A flag can represent error, a rare valid event, or a changed process.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Anomaly_detection>
- Why it was selected: General reference
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Outlier> (CC BY-SA 4.0).

Source-register note: Overlaps Statistical Outlier Analysis

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **robust_z:** [section operations](../../../11_Error_Detection_and_Intellectual_Integrity/operations.py).

**Scope boundary:** univariate MAD-based diagnostic, flags are not proof of error

[Repository map](../../../11_Error_Detection_and_Intellectual_Integrity/GITHUB.md) · [Original verification record](../../../verification_records/11_Error_Detection_and_Intellectual_Integrity/entries/11.03.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_diagnostic_no_default_truth: PASS
