# 01.10 · Epistemic Logic

01 Foundational Logic · source ID TS-010

## The system

Epistemic logic represents what an agent knows relative to the situations compatible with their information. A model of an agent’s information is not evidence that they actually had it.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/logic-epistemic/>
- Why it was selected: Knowledge/belief operators, axioms and multi-agent semantics
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Epistemic_modal_logic> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **check_frame:** [section operations](../../../01_Foundational_Logic/operations.py).
- **ref:modal:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).

**Scope boundary:** individual-agent accessibility component; not dynamic or factual knowledge assessment

[Repository map](../../../01_Foundational_Logic/GITHUB.md) · [Original verification record](../../../verification_records/01_Foundational_Logic/entries/01.10.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [REF-08](../../../verification_records/receipts/cases/REF-08.json): recorded shared fixture.

```
{"true_at_world":false}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_modal_frame_conditions: PASS
