# 04.10 · Sensitivity Analysis

04 Scientific Methodology · source ID TS-051

## The system

Sensitivity analysis varies inputs, assumptions, or models and measures how the result changes. It exposes consequential choices without deciding which one is right.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Sensitivity_analysis>
- Why it was selected: Covers local, global (Sobol) and variance-based methods with formulas
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Variance-based_sensitivity_analysis> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **robustness_envelope:** [section operations](../../../04_Scientific_Methodology/operations.py).

**Scope boundary:** comparison across specified assumptions, not global sensitivity indices

[Repository map](../../../04_Scientific_Methodology/GITHUB.md) · [Original verification record](../../../verification_records/04_Scientific_Methodology/entries/04.10.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_scenario_robustness: PASS
