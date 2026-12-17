# Argumentation

Computes outcomes in an argument graph and separates the parts of an argument. Acceptance in a chosen semantics is not independent verification of its factual claims.

## System files and checks

- [Repository and bibliography map](../../07_Argumentation/GITHUB.md) (candidate links, not packages all executed).
- [Python operations](../../07_Argumentation/operations.py) and [entry registry](../../07_Argumentation/registry.json).
- [Bundled run 7](../receipts/cases/ATLAS-07.json): exact input and observed result.
- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.

Catalog: 13 entries, 5 scoped or shared routes, 8 mapped only. 2 entries link to matching route-level evidence, not separate verdicts.

## Entry records

| ID | Entry | Status | Scope boundary |
|---|---|---|---|
| [07.01](entries/07.01.json) | Aristotelian Syllogisms | scoped_route_no_matched_fixture | first-order representation is possible; no natural-language parser |
| [07.02](entries/07.02.json) | Toulmin Argument Model | matched_route_fixture_not_entry_verdict | record-slot presence only; warrants must be assessed separately |
| [07.03](entries/07.03.json) | Dung's Argumentation Framework | matched_route_fixture_not_entry_verdict | grounded, preferred, and stable semantics on finite explicit attack graph |
| [07.04](entries/07.04.json) | Abstract Argumentation | scoped_route_no_matched_fixture | Dung is one implementation of the umbrella |
| [07.05](entries/07.05.json) | Structured Argumentation (ASPIC+) | mapped_not_implemented | give strict/defeasible rules, preferences, attack and defeat policy |
| [07.06](entries/07.06.json) | Bipolar Argumentation | mapped_not_implemented | choose how support modifies defeat before computing extensions |
| [07.07](entries/07.07.json) | Argumentation Schemes | mapped_not_implemented | identify scheme and critical questions; template match is not warranted conclusion |
| [07.08](entries/07.08.json) | Pragma-Dialectics | mapped_not_implemented | model dialogue roles and agreed procedural rules |
| [07.09](entries/07.09.json) | Informal Logic | mapped_not_implemented | record pragmatic context and presuppositions; keep semantic evaluation separate |
| [07.10](entries/07.10.json) | Argument Mapping | scoped_route_no_matched_fixture | structured and graph primitives only; no semantic extraction |
| [07.11](entries/07.11.json) | Defeater Theory | mapped_not_implemented | distinguish rebutting conclusion from undercutting inference |
| [07.12](entries/07.12.json) | Steelmanning | mapped_not_implemented | confirm the reconstructed argument with its strongest actual proponent or source |
| [07.13](entries/07.13.json) | Red Teaming | mapped_not_implemented | use authorized adversarial review of a claim, register failure conditions and report negatives |