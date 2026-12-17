# 06.08 · Fault Tree Analysis

06 Causality · source ID TS-078

## The system

Fault trees work backward from an undesired event to combinations of contributing failures. Quantifying risk requires event probabilities and assumptions about dependence.

## Where it comes from

- Preferred reading (Official handbook): <https://extapps.ksc.nasa.gov/reliability/Documents/Fault_Tree_Handbook_with_Aerospace_Applications_August_2002.pdf>
- Why it was selected: NASA Fault Tree Handbook (2002), US government work, public domain
- Source-register check date: 2026-11-30. Rights recorded by the register: Public domain (US government work); open.
- Alternate reading: <https://en.wikipedia.org/wiki/Fault_tree_analysis> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **fault_tree:** [section operations](../../../06_Causality/operations.py).

**Scope boundary:** Boolean gates over known events; no probability assumptions

[Repository map](../../../06_Causality/GITHUB.md) · [Original verification record](../../../verification_records/06_Causality/entries/06.08.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-06](../../../verification_records/receipts/cases/ATLAS-06.json): recorded shared fixture.

```
true
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_paired_and_tree: PASS
