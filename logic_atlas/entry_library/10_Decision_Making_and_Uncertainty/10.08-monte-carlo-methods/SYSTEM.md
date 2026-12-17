# 10.08 · Monte Carlo Methods

10 Decision Making and Uncertainty · source ID TS-130

## The system

Monte Carlo methods use repeated random samples to estimate quantities such as expected cost or a shortfall probability. Both the sampling model and sample count matter.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Monte_Carlo_method>
- Why it was selected: General reference with algorithms
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Markov_chain_Monte_Carlo> (CC BY-SA 4.0).

Source-register note: A computational method

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **discrete_monte_carlo:** [section operations](../../../10_Decision_Making_and_Uncertainty/operations.py).

**Scope boundary:** seeded categorical simulation, not a risk guarantee

[Repository map](../../../10_Decision_Making_and_Uncertainty/GITHUB.md) · [Original verification record](../../../verification_records/10_Decision_Making_and_Uncertainty/entries/10.08.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_monte_carlo_seed: PASS
