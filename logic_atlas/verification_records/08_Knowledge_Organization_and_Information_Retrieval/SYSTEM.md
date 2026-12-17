# Knowledge Organization and Information Retrieval

Finds and organizes material with ranking, categories, and explicit support relations. Retrieved text is a lead, not a logical consequence or a verified citation.

## System files and checks

- [Repository and bibliography map](../../08_Knowledge_Organization_and_Information_Retrieval/GITHUB.md) (candidate links, not packages all executed).
- [Python operations](../../08_Knowledge_Organization_and_Information_Retrieval/operations.py) and [entry registry](../../08_Knowledge_Organization_and_Information_Retrieval/registry.json).
- [Bundled run 8](../receipts/cases/ATLAS-08.json): exact input and observed result.
- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.

Catalog: 15 entries, 6 scoped or shared routes, 9 mapped only. 4 entries link to matching route-level evidence, not separate verdicts.

## Entry records

| ID | Entry | Status | Scope boundary |
|---|---|---|---|
| [08.01](entries/08.01.json) | Taxonomy | matched_route_fixture_not_entry_verdict | narrower-to-broader DAG closure, not a classifier |
| [08.02](entries/08.02.json) | Ontology | mapped_not_implemented | define vocabulary and axioms, distinguish open- and closed-world semantics |
| [08.03](entries/08.03.json) | Mereology | mapped_not_implemented | choose axioms for parthood; do not equate membership, class subsumption and part-of |
| [08.04](entries/08.04.json) | Knowledge Graphs | mapped_not_implemented | name edge semantics, schema, and provenance before graph traversal |
| [08.05](entries/08.05.json) | Semantic Networks | mapped_not_implemented | define relation types and inheritance logic |
| [08.06](entries/08.06.json) | Faceted Classification | mapped_not_implemented | define independent facets and controlled values |
| [08.07](entries/08.07.json) | Formal Concept Analysis | matched_route_fixture_not_entry_verdict | attribute closure on supplied complete incidence matrix, not a causal result |
| [08.08](entries/08.08.json) | Description Logic | mapped_not_implemented | select expressive fragment and an inference regime |
| [08.09](entries/08.09.json) | RDF / OWL | mapped_not_implemented | specify RDF syntax vs entailment and OWL profile; parsing alone is not reasoning |
| [08.10](entries/08.10.json) | Zettelkasten | mapped_not_implemented | choose atomic notes, stable identifiers and traceable links |
| [08.11](entries/08.11.json) | Provenance Graphs | scoped_route_no_matched_fixture | checksum primitive only; provenance graph and origin attestation not implemented |
| [08.12](entries/08.12.json) | Truth Maintenance Systems | matched_route_fixture_not_entry_verdict | positive rule support and withdrawal; narrower than full JTMS/ATMS |
| [08.13](entries/08.13.json) | Information Retrieval Theory | scoped_route_no_matched_fixture | BM25 is one retrieval model, never evidence by itself |
| [08.14](entries/08.14.json) | BM25 | matched_route_fixture_not_entry_verdict | explicit tokenization, positive IDF variant |
| [08.15](entries/08.15.json) | Semantic Retrieval | mapped_not_implemented | measure retrieval against judgments; embedding rank is not entailment |