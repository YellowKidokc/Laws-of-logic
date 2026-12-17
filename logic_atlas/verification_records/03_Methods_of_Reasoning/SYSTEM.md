# Methods of Reasoning

Compares candidate explanations, analogies, and finite constraints. A candidate covering the observations is not necessarily the best explanation or the cause.

## System files and checks

- [Repository and bibliography map](../../03_Methods_of_Reasoning/GITHUB.md) (candidate links, not packages all executed).
- [Python operations](../../03_Methods_of_Reasoning/operations.py) and [entry registry](../../03_Methods_of_Reasoning/registry.json).
- [Bundled run 3](../receipts/cases/ATLAS-03.json): exact input and observed result.
- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.

Catalog: 13 entries, 7 scoped or shared routes, 6 mapped only. 3 entries link to matching route-level evidence, not separate verdicts.

## Entry records

| ID | Entry | Status | Scope boundary |
|---|---|---|---|
| [03.01](entries/03.01.json) | Deduction | scoped_route_no_matched_fixture | alias to classical finite entailment for this scope only |
| [03.02](entries/03.02.json) | Induction | mapped_not_implemented | choose the sampling process, target population and inferential model |
| [03.03](entries/03.03.json) | Abduction | matched_route_fixture_not_entry_verdict | observation coverage filter, not automatic best explanation |
| [03.04](entries/03.04.json) | Analogical Reasoning | mapped_not_implemented | explicit mappings, preserved relations and relevant disanalogies |
| [03.05](entries/03.05.json) | First-Principles Reasoning | mapped_not_implemented | make premises explicit; independently motivate the stopping point |
| [03.06](entries/03.06.json) | Socratic Method | mapped_not_implemented | encode question and response logs, not an automatic truth verdict |
| [03.07](entries/03.07.json) | Dialectical Method | mapped_not_implemented | keep thesis, objection and response separate with proof burden and context |
| [03.08](entries/03.08.json) | Reductio ad Absurdum | scoped_route_no_matched_fixture | classical inconsistency of explicit assumptions; distinguish constructive variants |
| [03.09](entries/03.09.json) | Counterfactual Reasoning | scoped_route_no_matched_fixture | same deterministic SCM operation, not all counterfactual accounts |
| [03.10](entries/03.10.json) | Thought Experiments | mapped_not_implemented | state scenario and inference bridge, separate possibility from actuality |
| [03.11](entries/03.11.json) | Case-Based Reasoning | matched_route_fixture_not_entry_verdict | equal-weight Hamming distance over explicit complete features |
| [03.12](entries/03.12.json) | Defeasible Reasoning | scoped_route_no_matched_fixture | shares stable-model implementation; broader defeasibility is not one semantics |
| [03.13](entries/03.13.json) | Constraint-Based Reasoning | matched_route_fixture_not_entry_verdict | finite extensional table constraints only |