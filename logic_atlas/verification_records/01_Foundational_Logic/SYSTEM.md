# Foundational Logic

Checks entailment and countermodels under a specified logic, finite domain, frame, or trace. A contradiction in supplied premises is a result to disclose, not permission to call unrelated claims true.

## System files and checks

- [Repository and bibliography map](../../01_Foundational_Logic/GITHUB.md) (candidate links, not packages all executed).
- [Python operations](../../01_Foundational_Logic/operations.py) and [entry registry](../../01_Foundational_Logic/registry.json).
- [Bundled run 1](../receipts/cases/ATLAS-01.json): exact input and observed result.
- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.

Catalog: 16 entries, 14 scoped or shared routes, 2 mapped only. 14 entries link to matching route-level evidence, not separate verdicts.

## Entry records

| ID | Entry | Status | Scope boundary |
|---|---|---|---|
| [01.01](entries/01.01.json) | Law of Identity | matched_route_fixture_not_entry_verdict | reflexivity in supplied equality structure |
| [01.02](entries/01.02.json) | Law of Noncontradiction | matched_route_fixture_not_entry_verdict | not (P and not P), classical validity |
| [01.03](entries/01.03.json) | Law of Excluded Middle | matched_route_fixture_not_entry_verdict | classical validity versus constructive countermodel |
| [01.04](entries/01.04.json) | Principle of Sufficient Reason | matched_route_fixture_not_entry_verdict | optional explicit explanation relation; not a theorem of identity |
| [01.05](entries/01.05.json) | Propositional Logic | matched_route_fixture_not_entry_verdict | bounded truth-table entailment and countermodels |
| [01.06](entries/01.06.json) | Predicate Logic | matched_route_fixture_not_entry_verdict | closed sentence in a supplied finite model, not general FOL validity |
| [01.07](entries/01.07.json) | Modal Logic | matched_route_fixture_not_entry_verdict | truth at a world on a supplied finite frame |
| [01.08](entries/01.08.json) | Temporal Logic | matched_route_fixture_not_entry_verdict | finite trace semantics, not infinite-run LTL or branching CTL |
| [01.09](entries/01.09.json) | Deontic Logic | matched_route_fixture_not_entry_verdict | SDL-style serial frame component only; not a policy interpreter |
| [01.10](entries/01.10.json) | Epistemic Logic | matched_route_fixture_not_entry_verdict | individual-agent accessibility component; not dynamic or factual knowledge assessment |
| [01.11](entries/01.11.json) | Intuitionistic Logic | matched_route_fixture_not_entry_verdict | finite propositional Kripke forcing |
| [01.12](entries/01.12.json) | Paraconsistent Logic | matched_route_fixture_not_entry_verdict | finite FDE entailment; neither silence nor contradiction defaults to classical false |
| [01.13](entries/01.13.json) | Fuzzy Logic | matched_route_fixture_not_entry_verdict | fixed min/max/complement; not probability |
| [01.14](entries/01.14.json) | Nonmonotonic Logic | matched_route_fixture_not_entry_verdict | small normal ground programs, not all nonmonotonic logics |
| [01.15](entries/01.15.json) | Relevance Logic | mapped_not_implemented | choose a relevance calculus and check a canonical oracle first; not keyword overlap |
| [01.16](entries/01.16.json) | Type Theory | mapped_not_implemented | kernel-level adapter candidate in Lean; do not equate Python typing with a proof |