# 11.09 · Calibration Theory

11 Error Detection and Intellectual Integrity · source ID TS-143

## The system

Calibration compares stated probabilities with observed frequencies for comparable predictions. Good calibration does not by itself imply good discrimination.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Calibration_(statistics)>
- Why it was selected: Forecast-calibration sense; Brier score as backup
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Brier_score> (CC BY-SA 4.0).

Source-register note: Name is loose; 'forecast calibration' or 'scoring rules' is the real field

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **brier_score:** [section operations](../../../11_Error_Detection_and_Intellectual_Integrity/operations.py).

**Scope boundary:** probabilistic score, not a pure calibration measure

[Repository map](../../../11_Error_Detection_and_Intellectual_Integrity/GITHUB.md) · [Original verification record](../../../verification_records/11_Error_Detection_and_Intellectual_Integrity/entries/11.09.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-11](../../../verification_records/receipts/cases/ATLAS-11.json): recorded shared fixture.

```
0.039999999999999994
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_diagnostic_no_default_truth: PASS
