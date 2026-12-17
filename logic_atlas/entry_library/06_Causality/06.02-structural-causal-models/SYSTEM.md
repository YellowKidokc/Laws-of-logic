# 06.02 · Structural Causal Models

06 Causality · source ID TS-072

## The system

A structural causal model gives equations for variables in terms of their causes and background factors. An intervention changes a variable’s equation rather than merely conditioning on its value.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/causal-models/>
- Why it was selected: SEP 'Causal Models' gives structural equations, DAGs and interventions
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Causal_model> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **evaluate_scm:** [section operations](../../../06_Causality/operations.py).

**Scope boundary:** evaluate declared acyclic structural equations

[Repository map](../../../06_Causality/GITHUB.md) · [Original verification record](../../../verification_records/06_Causality/entries/06.02.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_intervention_breaks_incoming_equation_not_ancestors: PASS
