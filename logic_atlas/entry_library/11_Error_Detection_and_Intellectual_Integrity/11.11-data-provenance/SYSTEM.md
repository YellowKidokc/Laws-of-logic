# 11.11 · Data Provenance

11 Error Detection and Intellectual Integrity · source ID TS-145

## The system

Data provenance records where data came from and how it was collected, transformed, or combined. It makes the result traceable without guaranteeing that the inputs were correct.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Data_lineage>
- Why it was selected: Data lineage and provenance; W3C PROV is the formal standard
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://www.w3.org/TR/prov-overview/> (W3C Document License).

Source-register note: Duplicates Provenance Graphs (section 8)

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **checksum_matches:** [section operations](../../../11_Error_Detection_and_Intellectual_Integrity/operations.py).

**Scope boundary:** byte-integrity primitive; never asserts origin or honest replacement

[Repository map](../../../11_Error_Detection_and_Intellectual_Integrity/GITHUB.md) · [Original verification record](../../../verification_records/11_Error_Detection_and_Intellectual_Integrity/entries/11.11.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_hash_change: PASS
