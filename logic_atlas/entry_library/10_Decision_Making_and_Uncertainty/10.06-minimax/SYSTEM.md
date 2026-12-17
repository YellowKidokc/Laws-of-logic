# 10.06 · Minimax

10 Decision Making and Uncertainty · source ID TS-128

## The system

Minimax chooses the action with the least bad worst-case loss among the scenarios considered. It does not need a probability for each scenario.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Minimax>
- Why it was selected: Formal definition in game and decision theory
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Minimax_theorem> (CC BY-SA 4.0).

Source-register note: A decision rule, not a system

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **minimax_losses:** [section operations](../../../10_Decision_Making_and_Uncertainty/operations.py).

**Scope boundary:** loss-table decision rule; not an adversarial game search

[Repository map](../../../10_Decision_Making_and_Uncertainty/GITHUB.md) · [Original verification record](../../../verification_records/10_Decision_Making_and_Uncertainty/entries/10.06.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_decision_criteria: PASS
