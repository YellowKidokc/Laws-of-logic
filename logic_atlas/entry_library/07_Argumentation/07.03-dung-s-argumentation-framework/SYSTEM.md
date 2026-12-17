# 07.03 · Dung's Argumentation Framework

07 Argumentation · source ID TS-084

## The system

Dung’s framework represents arguments as nodes and attacks as directed links. A rule such as grounded or preferred semantics determines which sets count as acceptable.

## Where it comes from

- Preferred reading (Original paper): <https://www.sciencedirect.com/science/article/pii/000437029400041X>
- Why it was selected: Dung (1995), Artificial Intelligence 77: the defining paper; Elsevier open archive
- Source-register check date: 2026-11-30. Rights recorded by the register: Check before copying; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Argumentation_framework> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **ref:grounded:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).
- **extensions:** [section operations](../../../07_Argumentation/operations.py).

**Scope boundary:** grounded, preferred, and stable semantics on finite explicit attack graph

[Repository map](../../../07_Argumentation/GITHUB.md) · [Original verification record](../../../verification_records/07_Argumentation/entries/07.03.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-07](../../../verification_records/receipts/cases/ATLAS-07.json): recorded shared fixture.

```
{"has_stable_extension":true,"preferred":[["A"],["B"]],"stable":[["A"],["B"]]}
```
- [REF-09](../../../verification_records/receipts/cases/REF-09.json): recorded shared fixture.

```
{"in":["claim","reply"],"out":["rebuttal"],"rounds":[["reply"],["claim"]],"undecided":["loop"]}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_argument_extensions: PASS
