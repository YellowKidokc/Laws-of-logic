# 01.02 · Law of Noncontradiction

01 Foundational Logic · source ID TS-002

## The system

In classical logic, a proposition and its negation cannot both be true in the same interpretation. A record can nevertheless contain conflicting reports about them.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/contradiction/>
- Why it was selected: Dedicated entry on the law of non-contradiction and its defenders and critics
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Law_of_noncontradiction> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **ref:classical:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).

**Scope boundary:** not (P and not P), classical validity

[Repository map](../../../01_Foundational_Logic/GITHUB.md) · [Original verification record](../../../verification_records/01_Foundational_Logic/entries/01.02.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [REF-01](../../../verification_records/receipts/cases/REF-01.json): recorded shared fixture.

```
{"countermodel":null,"entails":true,"premises_satisfiable":true,"status":"entails"}
```
- [REF-02](../../../verification_records/receipts/cases/REF-02.json): recorded shared fixture.

```
{"countermodel":null,"entails":true,"premises_satisfiable":true,"status":"entails"}
```
- [REF-03](../../../verification_records/receipts/cases/REF-03.json): recorded shared fixture.

```
{"countermodel":{"P":false,"Q":true},"entails":false,"premises_satisfiable":true,"status":"countermodel"}
```
- [REF-04](../../../verification_records/receipts/cases/REF-04.json): recorded shared fixture.

```
{"countermodel":null,"entails":true,"premises_satisfiable":false,"status":"vacuous_entailment"}
```
