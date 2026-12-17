# 05.10 · Hoare Logic

05 Mathematical and Formal Verification · source ID TS-066

## The system

Hoare logic relates a program to a precondition and postcondition. Partial correctness says the postcondition holds if the precondition holds and execution terminates.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Hoare_logic>
- Why it was selected: States the Hoare triple axioms and rules in full; Hoare's 1969 CACM paper is the original
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://dl.acm.org/doi/10.1145/363235.363259> (Check before copying).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **finite_hoare:** [section operations](../../../05_Mathematical_and_Formal_Verification/operations.py).

**Scope boundary:** partial correctness over modeled terminating transitions; not total correctness

[Repository map](../../../05_Mathematical_and_Formal_Verification/GITHUB.md) · [Original verification record](../../../verification_records/05_Mathematical_and_Formal_Verification/entries/05.10.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_hoare_partial_not_termination: PASS
