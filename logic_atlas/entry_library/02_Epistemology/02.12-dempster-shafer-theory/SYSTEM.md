# 02.12 · Dempster–Shafer Theory

02 Epistemology · source ID TS-028

## The system

Dempster–Shafer theory can assign support to a set of possibilities without allocating it to one member. Belief and plausibility bound support, while combination depends on how the sources are related.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Dempster%E2%80%93Shafer_theory>
- Why it was selected: Gives the mass function, belief/plausibility and Dempster's rule formally; Shafer's 1976 book is copyrighted
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://plato.stanford.edu/entries/formal-belief/> (Copyrighted, free to read).

Source-register note: A formal calculus; sits better in decision/uncertainty (section 10)

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **ref:belief_bounds:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).
- **ref:dempster_combine:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).

**Scope boundary:** exact masses; total conflict and source-distinctness assumptions visible

[Repository map](../../../02_Epistemology/GITHUB.md) · [Original verification record](../../../verification_records/02_Epistemology/entries/02.12.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [REF-10](../../../verification_records/receipts/cases/REF-10.json): recorded shared fixture.

```
{"belief":"1/4","plausibility":"1"}
```
- [REF-14](../../../verification_records/receipts/cases/REF-14.json): recorded shared fixture.

```
{"conflict":"3/10","frame":["A","B"],"masses":[{"mass":"3/7","subset":["A"]},{"mass":"2/7","subset":["A","B"]},{"mass":"2/7","subset":["B"]}]}
```
