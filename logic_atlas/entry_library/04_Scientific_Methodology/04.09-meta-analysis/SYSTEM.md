# 04.09 · Meta-Analysis

04 Scientific Methodology · source ID TS-050

## The system

Meta-analysis statistically combines effect estimates from several studies under a specified model. The estimate depends on study selection, weights, and how differences are handled.

## Where it comes from

- Preferred reading (Official handbook): <https://training.cochrane.org/handbook/current/chapter-10>
- Why it was selected: Cochrane Handbook ch.10 states the meta-analysis models and assumptions
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Meta-analysis> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **fixed_effect_meta:** [section operations](../../../04_Scientific_Methodology/operations.py).

**Scope boundary:** common-effect inverse-variance estimate; independence and supplied standard errors matter

[Repository map](../../../04_Scientific_Methodology/GITHUB.md) · [Original verification record](../../../verification_records/04_Scientific_Methodology/entries/04.09.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_fixed_meta: PASS
