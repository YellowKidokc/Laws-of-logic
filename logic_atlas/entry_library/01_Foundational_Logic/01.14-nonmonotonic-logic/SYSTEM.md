# 01.14 · Nonmonotonic Logic

01 Foundational Logic · source ID TS-014

## The system

In nonmonotonic logic, new information can defeat a conclusion that was previously warranted. Learning about an exception can withdraw a general default.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/logic-nonmonotonic/>
- Why it was selected: Default logic, circumscription and preferential consequence stated formally
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Non-monotonic_logic> (CC BY-SA 4.0).

Source-register note: Overlaps Defeasible Reasoning (section 3)

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **stable_models:** [section operations](../../../01_Foundational_Logic/operations.py).

**Scope boundary:** small normal ground programs, not all nonmonotonic logics

[Repository map](../../../01_Foundational_Logic/GITHUB.md) · [Original verification record](../../../verification_records/01_Foundational_Logic/entries/01.14.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-01](../../../verification_records/receipts/cases/ATLAS-01.json): recorded shared fixture.

```
[["bird","exception"]]
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_defeasible_stable_models: PASS
