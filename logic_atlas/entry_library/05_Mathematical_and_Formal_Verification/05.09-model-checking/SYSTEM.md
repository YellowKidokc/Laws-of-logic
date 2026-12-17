# 05.09 · Model Checking

05 Mathematical and Formal Verification · source ID TS-065

## The system

Model checking systematically examines a state-transition model against a formal property. A failure can be accompanied by a concrete counterexample trace.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Model_checking>
- Why it was selected: Defines the problem (M ⊨ φ) and the main algorithms
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Computation_tree_logic> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **reachability:** [section operations](../../../05_Mathematical_and_Formal_Verification/operations.py).

**Scope boundary:** finite-state safety with shortest witness; not general liveness

[Repository map](../../../05_Mathematical_and_Formal_Verification/GITHUB.md) · [Original verification record](../../../verification_records/05_Mathematical_and_Formal_Verification/entries/05.09.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-05](../../../verification_records/receipts/cases/ATLAS-05.json): recorded shared fixture.

```
{"path":["s0","s1","bad"],"status":"counterexample"}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_shortest_counterexample: PASS
