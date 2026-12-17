# Causality

Evaluates explicit causal graphs, interventions, and fault conditions. Graph direction and structural assumptions are inputs, not discoveries of the code.

## System files and checks

- [Repository and bibliography map](../../06_Causality/GITHUB.md) (candidate links, not packages all executed).
- [Python operations](../../06_Causality/operations.py) and [entry registry](../../06_Causality/registry.json).
- [Bundled run 6](../receipts/cases/ATLAS-06.json): exact input and observed result.
- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.

Catalog: 11 entries, 6 scoped or shared routes, 5 mapped only. 5 entries link to matching route-level evidence, not separate verdicts.

## Entry records

| ID | Entry | Status | Scope boundary |
|---|---|---|---|
| [06.01](entries/06.01.json) | Pearl's Causal Calculus | matched_route_fixture_not_entry_verdict | explicit do intervention on supplied deterministic SCM; no general do-calculus calculus/identification |
| [06.02](entries/06.02.json) | Structural Causal Models | matched_route_fixture_not_entry_verdict | evaluate declared acyclic structural equations |
| [06.03](entries/06.03.json) | Directed Acyclic Graphs | matched_route_fixture_not_entry_verdict | DAG structural check; not an identification or arrow-validity test |
| [06.04](entries/06.04.json) | Potential Outcomes Framework | matched_route_fixture_not_entry_verdict | arithmetic on supplied paired outcomes, not identification in observational data |
| [06.05](entries/06.05.json) | Counterfactual Analysis | scoped_route_no_matched_fixture | hold exogenous background fixed and compare interventions; no abduction from partial evidence |
| [06.06](entries/06.06.json) | Root Cause Analysis | mapped_not_implemented | record alternative mechanisms and independent diagnostic evidence |
| [06.07](entries/06.07.json) | Five Whys | mapped_not_implemented | record evidence at every proposed why, do not force five steps or a single cause |
| [06.08](entries/06.08.json) | Fault Tree Analysis | matched_route_fixture_not_entry_verdict | Boolean gates over known events; no probability assumptions |
| [06.09](entries/06.09.json) | Event Tree Analysis | mapped_not_implemented | define event branches and conditional dependence before computing probabilities |
| [06.10](entries/06.10.json) | Process Tracing | mapped_not_implemented | collect temporal evidence that discriminates among mechanisms |
| [06.11](entries/06.11.json) | System Dynamics | mapped_not_implemented | specify state equations, initial conditions and delays; feedback is not an acyclic SCM |