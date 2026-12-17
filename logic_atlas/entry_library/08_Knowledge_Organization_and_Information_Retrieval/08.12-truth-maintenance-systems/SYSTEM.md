# 08.12 · Truth Maintenance Systems

08 Knowledge Organization and Information Retrieval · source ID TS-106

## The system

A truth maintenance system records justifications for conclusions and revisits them when inputs change. Another valid justification can keep a conclusion supported.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Reason_maintenance>
- Why it was selected: Covers JTMS and ATMS; Doyle 1979 is the original
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Belief_revision> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **supported_closure:** [section operations](../../../08_Knowledge_Organization_and_Information_Retrieval/operations.py).

**Scope boundary:** positive rule support and withdrawal; narrower than full JTMS/ATMS

[Repository map](../../../08_Knowledge_Organization_and_Information_Retrieval/GITHUB.md) · [Original verification record](../../../verification_records/08_Knowledge_Organization_and_Information_Retrieval/entries/08.12.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-08](../../../verification_records/receipts/cases/ATLAS-08.json): recorded shared fixture.

```
{"active_reasons":{"B":[],"C":[["B"]]},"supported":["B","C"]}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_tms_alt_reasons_and_cycles: PASS
