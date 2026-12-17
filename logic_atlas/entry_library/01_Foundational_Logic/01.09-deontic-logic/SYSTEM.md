# 01.09 · Deontic Logic

01 Foundational Logic · source ID TS-009

## The system

Deontic logic formalizes obligations, permissions, and prohibitions. It can draw consequences from supplied rules without establishing who has authority to impose them.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/logic-deontic/>
- Why it was selected: Standard deontic logic axioms and its paradoxes
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Deontic_logic> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **check_frame:** [section operations](../../../01_Foundational_Logic/operations.py).
- **ref:modal:** [reference runner](../../../01_Foundational_Logic/reference/run_logic.py) and [reference modules](../../../01_Foundational_Logic/reference/README.md).

**Scope boundary:** SDL-style serial frame component only; not a policy interpreter

[Repository map](../../../01_Foundational_Logic/GITHUB.md) · [Original verification record](../../../verification_records/01_Foundational_Logic/entries/01.09.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [REF-08](../../../verification_records/receipts/cases/REF-08.json): recorded shared fixture.

```
{"true_at_world":false}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_modal_frame_conditions: PASS
