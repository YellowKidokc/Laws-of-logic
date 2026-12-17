# 01.05 · Propositional Logic

01 Foundational Logic · source ID TS-005

## The system

Propositional logic tracks how connectives combine whole statements. A conclusion follows classically if there is no truth assignment that makes every premise true and the conclusion false.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/logic-propositional/>
- Why it was selected: Dedicated SEP entry with syntax, semantics and proof systems
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Propositional_calculus> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **ref:classical:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).
- **classical_equivalent:** [section operations](../../../01_Foundational_Logic/operations.py).

**Scope boundary:** bounded truth-table entailment and countermodels

[Repository map](../../../01_Foundational_Logic/GITHUB.md) · [Original verification record](../../../verification_records/01_Foundational_Logic/entries/01.05.json) · [Folder metadata](METADATA.json)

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

Unit tests that actually called the matching route:
- atlas:test_catalog.Catalog.test_semantic_dedup_respects_context: PASS
