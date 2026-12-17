# 06.04 · Potential Outcomes Framework

06 Causality · source ID TS-074

## The system

The potential outcomes framework compares outcomes the same unit would have under different treatments. Since only one is normally observed, design and assumptions determine which effects can be estimated.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Rubin_causal_model>
- Why it was selected: States potential outcomes, SUTVA and the fundamental problem of causal inference
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://plato.stanford.edu/entries/causal-models/> (Copyrighted, free to read).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **paired_potential_outcomes:** [section operations](../../../06_Causality/operations.py).

**Scope boundary:** arithmetic on supplied paired outcomes, not identification in observational data

[Repository map](../../../06_Causality/GITHUB.md) · [Original verification record](../../../verification_records/06_Causality/entries/06.04.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_paired_and_tree: PASS
