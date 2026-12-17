# 06.03 · Directed Acyclic Graphs

06 Causality · source ID TS-073

## The system

A directed acyclic graph has arrows but no directed path returning to its start. A causal reading requires assumptions about what arrows mean and which variables are represented.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Directed_acyclic_graph>
- Why it was selected: Formal definition and properties; causal use covered by SEP 'Causal Models'
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://plato.stanford.edu/entries/causal-models/> (Copyrighted, free to read).

Source-register note: A mathematical object, not a system; part of Structural Causal Models

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **topological_order:** [section operations](../../../06_Causality/operations.py).

**Scope boundary:** DAG structural check; not an identification or arrow-validity test

[Repository map](../../../06_Causality/GITHUB.md) · [Original verification record](../../../verification_records/06_Causality/entries/06.03.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_cycle_rejected: PASS
- atlas:test_sections.Operations.test_intervention_breaks_incoming_equation_not_ancestors: PASS
