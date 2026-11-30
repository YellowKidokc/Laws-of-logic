# 08: GitHub reuse candidates

These are upstream candidates, not bundled dependencies or passed runtime checks.

| Folder | Reusable repos and narrow role | Do not claim |
|---|---|---|
| 08 Knowledge organization/retrieval | [RDFLib](https://github.com/RDFLib/rdflib) (BSD-3-Clause) for triples and queries; [OWL API](https://github.com/owlcs/owlapi) for OWL access (Java); [concepts](https://github.com/xflr6/concepts) (MIT) for FCA lattices; [LTMS](https://github.com/pisanuw/ltms) (MIT on original code) for support tracking and retraction; [Pyserini](https://github.com/castorini/pyserini) for sparse/dense retrieval. | RDF parsing is not OWL reasoner completeness; high BM25/embedding scores are not entailment; a support trace does not certify its premises. |
