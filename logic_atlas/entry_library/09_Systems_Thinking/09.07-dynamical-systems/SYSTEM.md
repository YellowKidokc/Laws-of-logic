# 09.07 · Dynamical Systems

09 Systems Thinking · source ID TS-116

## The system

Dynamical systems study how a state evolves under a specified rule, including fixed points, stability, and trajectories from different initial conditions.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Dynamical_system>
- Why it was selected: Formal definition (state space, evolution map)
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://plato.stanford.edu/entries/chaos/> (Copyrighted, free to read).

Source-register note: A branch of mathematics; fits section 5

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **scalar_dynamics:** [section operations](../../../09_Systems_Thinking/operations.py).

**Scope boundary:** scalar affine recurrence and stability condition

[Repository map](../../../09_Systems_Thinking/GITHUB.md) · [Original verification record](../../../verification_records/09_Systems_Thinking/entries/09.07.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-09](../../../verification_records/receipts/cases/ATLAS-09.json): recorded shared fixture.

```
{"asymptotic_contraction":true,"trace":[0,1.0,1.5,1.75]}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_dynamics: PASS
