# 02.11 · Belief Revision Theory (AGM)

02 Epistemology · source ID TS-027

## The system

AGM belief revision distinguishes adding information, withdrawing a belief, and accommodating new information while recovering consistency. Its postulates constrain revision without prescribing a unique revision in every case.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/logic-belief-revision/>
- Why it was selected: States the AGM postulates for expansion, contraction and revision explicitly; original 1985 paper is paywalled
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Belief_revision> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **revise_ranked_models:** [section operations](../../../02_Epistemology/operations.py).

**Scope boundary:** fixed total preorder over finite models; no arbitrary or iterated AGM claim

[Repository map](../../../02_Epistemology/GITHUB.md) · [Original verification record](../../../verification_records/02_Epistemology/entries/02.11.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-02](../../../verification_records/receipts/cases/ATLAS-02.json): recorded shared fixture.

```
{"prior_models":["old"],"revised_models":["near"],"status":"revised_under_fixed_preorder"}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_ranked_revision: PASS
