# 03.11 · Case-Based Reasoning

03 Methods of Reasoning · source ID TS-039

## The system

Case-based reasoning retrieves earlier cases and adapts their solutions to a new problem. How cases are chosen and which differences matter are part of the method.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Case-based_reasoning>
- Why it was selected: Gives the 4R cycle (retrieve, reuse, revise, retain); AI method, not in SEP
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://www.iiia.csic.es/~enric/papers/AICom.pdf> (Check before copying).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **nearest_cases:** [section operations](../../../03_Methods_of_Reasoning/operations.py).

**Scope boundary:** equal-weight Hamming distance over explicit complete features

[Repository map](../../../03_Methods_of_Reasoning/GITHUB.md) · [Original verification record](../../../verification_records/03_Methods_of_Reasoning/entries/03.11.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_nearest_cases: PASS
