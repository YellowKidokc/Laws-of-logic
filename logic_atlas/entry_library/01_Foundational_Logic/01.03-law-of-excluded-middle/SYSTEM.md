# 01.03 · Law of Excluded Middle

01 Foundational Logic · source ID TS-003

## The system

Classical logic validates “P or not P” for every proposition P. Intuitionistic logic does not license the general rule without a proof of one side.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Law_of_excluded_middle>
- Why it was selected: No dedicated SEP entry; Wikipedia states the law, its history and intuitionist rejection cleanly
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://plato.stanford.edu/entries/logic-intuitionistic/> (Copyrighted, free to read).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **ref:classical:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).
- **ref:intuitionistic:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).

**Scope boundary:** classical validity versus constructive countermodel

[Repository map](../../../01_Foundational_Logic/GITHUB.md) · [Original verification record](../../../verification_records/01_Foundational_Logic/entries/01.03.json) · [Folder metadata](METADATA.json)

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
- [REF-12](../../../verification_records/receipts/cases/REF-12.json): recorded shared fixture.

```
{"forced_at_world":false}
```
