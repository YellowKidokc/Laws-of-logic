# 06.01 · Pearl's Causal Calculus

06 Causality · source ID TS-071

## The system

Pearl’s causal calculus supplies rules for reducing some intervention questions to expressions estimable from available distributions. The graph’s assumptions determine which effects are identified.

## Where it comes from

- Preferred reading (Original paper): <https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf>
- Why it was selected: Pearl (2009) 'Causal inference in statistics: an overview' (Statistics Surveys, open access) states the do-calculus rules
- Source-register check date: 2026-11-30. Rights recorded by the register: Check before copying; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Do-calculus> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **evaluate_scm:** [section operations](../../../06_Causality/operations.py).

**Scope boundary:** explicit do intervention on supplied deterministic SCM; no general do-calculus calculus/identification

[Repository map](../../../06_Causality/GITHUB.md) · [Original verification record](../../../verification_records/06_Causality/entries/06.01.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_intervention_breaks_incoming_equation_not_ancestors: PASS
