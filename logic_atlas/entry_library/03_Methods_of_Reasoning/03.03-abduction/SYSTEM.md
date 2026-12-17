# 03.03 · Abduction

03 Methods of Reasoning · source ID TS-031

## The system

Abduction compares hypotheses by how well they explain the observations. An explanation’s fit does not by itself show it is the true cause.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/abduction/>
- Why it was selected: Dedicated SEP entry on inference to the best explanation
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Abductive_reasoning> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **explaining_candidates:** [section operations](../../../03_Methods_of_Reasoning/operations.py).

**Scope boundary:** observation coverage filter, not automatic best explanation

[Repository map](../../../03_Methods_of_Reasoning/GITHUB.md) · [Original verification record](../../../verification_records/03_Methods_of_Reasoning/entries/03.03.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-03](../../../verification_records/receipts/cases/ATLAS-03.json): recorded shared fixture.

```
["A","B"]
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_covers_not_best: PASS
