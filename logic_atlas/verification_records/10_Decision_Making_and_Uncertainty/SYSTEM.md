# Decision Making and Uncertainty

Compares choices using stated payoffs, probabilities, or robustness criteria. The program does not choose the user's values or validate a forecast.

## System files and checks

- [Repository and bibliography map](../../10_Decision_Making_and_Uncertainty/GITHUB.md) (candidate links, not packages all executed).
- [Python operations](../../10_Decision_Making_and_Uncertainty/operations.py) and [entry registry](../../10_Decision_Making_and_Uncertainty/registry.json).
- [Bundled run 10](../receipts/cases/ATLAS-10.json): exact input and observed result.
- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.

Catalog: 12 entries, 8 scoped or shared routes, 4 mapped only. 5 entries link to matching route-level evidence, not separate verdicts.

## Entry records

| ID | Entry | Status | Scope boundary |
|---|---|---|---|
| [10.01](entries/10.01.json) | Bayesian Decision Theory | matched_route_fixture_not_entry_verdict | evaluate specified Bayes utilities; do not infer a utility model |
| [10.02](entries/10.02.json) | Expected Utility Theory | scoped_route_no_matched_fixture | shared expected utility operation; normative commitments differ |
| [10.03](entries/10.03.json) | Multi-Criteria Decision Analysis | mapped_not_implemented | specify scaling, orientation, criteria weights and trade-offs |
| [10.04](entries/10.04.json) | Analytic Hierarchy Process | mapped_not_implemented | require reciprocal pairwise comparisons and report consistency |
| [10.05](entries/10.05.json) | Pareto Analysis | matched_route_fixture_not_entry_verdict | non-dominated alternatives for maximize-oriented criteria |
| [10.06](entries/10.06.json) | Minimax | matched_route_fixture_not_entry_verdict | loss-table decision rule; not an adversarial game search |
| [10.07](entries/10.07.json) | Robust Decision Making | scoped_route_no_matched_fixture | worst observed scenario is one criterion, not general robust decision making |
| [10.08](entries/10.08.json) | Monte Carlo Methods | matched_route_fixture_not_entry_verdict | seeded categorical simulation, not a risk guarantee |
| [10.09](entries/10.09.json) | Information Gain | scoped_route_no_matched_fixture | entropy prerequisite; full conditional information gain not wired |
| [10.10](entries/10.10.json) | Value of Information | matched_route_fixture_not_entry_verdict | perfect information bound under stated utility model, not sample information |
| [10.11](entries/10.11.json) | OODA Loop | mapped_not_implemented | log observations, orientation assumptions, decisions and outcome feedback |
| [10.12](entries/10.12.json) | Prospect Theory | mapped_not_implemented | specify reference point, value function and probability weighting rather than substituting expected utility |