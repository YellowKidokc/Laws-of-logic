# 09.03 · Control Theory

09 Systems Thinking · source ID TS-112

## The system

Control theory studies how inputs steer a dynamical system. Guarantees depend on the model, measurements, and allowed inputs.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Control_theory>
- Why it was selected: Feedback, stability and controllers; Åström & Murray's 'Feedback Systems' is the free textbook
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://www.cds.caltech.edu/~murray/amwiki/> (Check before copying).

Source-register note: Overlaps Cybernetics

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **scalar_dynamics:** [section operations](../../../09_Systems_Thinking/operations.py).

**Scope boundary:** one scalar discrete contraction test, not general control synthesis

[Repository map](../../../09_Systems_Thinking/GITHUB.md) · [Original verification record](../../../verification_records/09_Systems_Thinking/entries/09.03.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-09](../../../verification_records/receipts/cases/ATLAS-09.json): recorded shared fixture.

```
{"asymptotic_contraction":true,"trace":[0,1.0,1.5,1.75]}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_dynamics: PASS
