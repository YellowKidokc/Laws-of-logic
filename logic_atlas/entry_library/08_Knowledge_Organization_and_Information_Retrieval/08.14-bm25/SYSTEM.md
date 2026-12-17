# 08.14 · BM25

08 Knowledge Organization and Information Retrieval · source ID TS-108

## The system

BM25 ranks documents using query term matches adjusted for rarity, frequency, and document length. Its score expresses match strength, not truth.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Okapi_BM25>
- Why it was selected: Gives the BM25 formula and parameters
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://nlp.stanford.edu/IR-book/html/htmledition/okapi-bm25-a-non-binary-model-1.html> (Copyrighted, free to read).

Source-register note: An algorithm inside IR theory, not a system

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **bm25:** [section operations](../../../08_Knowledge_Organization_and_Information_Retrieval/operations.py).

**Scope boundary:** explicit tokenization, positive IDF variant

[Repository map](../../../08_Knowledge_Organization_and_Information_Retrieval/GITHUB.md) · [Original verification record](../../../verification_records/08_Knowledge_Organization_and_Information_Retrieval/entries/08.14.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_bm25_order: PASS
