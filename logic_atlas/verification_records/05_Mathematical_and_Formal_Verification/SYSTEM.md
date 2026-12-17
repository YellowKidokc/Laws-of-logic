# Mathematical and Formal Verification

Checks finite reachability, logical invariants, and scoped formal properties. Distinguish a finite counterexample from an unrestricted proof and partial correctness from termination.

## System files and checks

- [Repository and bibliography map](../../05_Mathematical_and_Formal_Verification/GITHUB.md) (candidate links, not packages all executed).
- [Python operations](../../05_Mathematical_and_Formal_Verification/operations.py) and [entry registry](../../05_Mathematical_and_Formal_Verification/registry.json).
- [Bundled run 5](../receipts/cases/ATLAS-05.json): exact input and observed result.
- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.

Catalog: 14 entries, 7 scoped or shared routes, 7 mapped only. 4 entries link to matching route-level evidence, not separate verdicts.

## Entry records

| ID | Entry | Status | Scope boundary |
|---|---|---|---|
| [05.01](entries/05.01.json) | Axiomatic Method | mapped_not_implemented | track axioms separately from theorems, premises and definitions |
| [05.02](entries/05.02.json) | Set Theory | matched_route_fixture_not_entry_verdict | finite set operation, not a formalization of ZFC |
| [05.03](entries/05.03.json) | Category Theory | mapped_not_implemented | specify objects, arrows, identities and composition before checking laws |
| [05.04](entries/05.04.json) | Model Theory | scoped_route_no_matched_fixture | one finite interpretation of a closed formula |
| [05.05](entries/05.05.json) | Proof Theory | mapped_not_implemented | choose syntax, inference rules, proof objects and proof theory target |
| [05.06](entries/05.06.json) | Computability Theory | mapped_not_implemented | distinguish bounded simulation from general halting/decidability results |
| [05.07](entries/05.07.json) | Information Theory | matched_route_fixture_not_entry_verdict | Shannon entropy of explicit discrete distribution |
| [05.08](entries/05.08.json) | Formal Verification | scoped_route_no_matched_fixture | umbrella; selected finite checks only |
| [05.09](entries/05.09.json) | Model Checking | matched_route_fixture_not_entry_verdict | finite-state safety with shortest witness; not general liveness |
| [05.10](entries/05.10.json) | Hoare Logic | matched_route_fixture_not_entry_verdict | partial correctness over modeled terminating transitions; not total correctness |
| [05.11](entries/05.11.json) | Automated Theorem Proving | mapped_not_implemented | use a named calculus and independently verified proof certificates or countermodels |
| [05.12](entries/05.12.json) | SAT/SMT Solving | scoped_route_no_matched_fixture | truth-table bounded Boolean SAT ingredients; no general SMT |
| [05.13](entries/05.13.json) | Abstract Interpretation | mapped_not_implemented | specify abstract domain, transfer functions and soundness relation |
| [05.14](entries/05.14.json) | Algebraic Specification | mapped_not_implemented | specify signatures, sorts and laws; validate supplied algebra separately from derivation |