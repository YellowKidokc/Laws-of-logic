# 08.01 · Taxonomy

08 Knowledge Organization and Information Retrieval · source ID TS-095

## The system

A taxonomy organizes entities by category, often from broader to narrower. A category relation says what something is, not necessarily what it contains.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Taxonomy>
- Why it was selected: General reference across fields
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://en.wikipedia.org/wiki/Hierarchical_classification> (CC BY-SA 4.0).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **taxonomy_ancestors:** [section operations](../../../08_Knowledge_Organization_and_Information_Retrieval/operations.py).

**Scope boundary:** narrower-to-broader DAG closure, not a classifier

[Repository map](../../../08_Knowledge_Organization_and_Information_Retrieval/GITHUB.md) · [Original verification record](../../../verification_records/08_Knowledge_Organization_and_Information_Retrieval/entries/08.01.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_taxonomy_cycle: PASS
