# 11.05 · Error Propagation

11 Error Detection and Intellectual Integrity · source ID TS-139

## The system

Error propagation estimates how errors or uncertainty in inputs affect a calculated output. Dependence can reinforce or offset the effects.

## Where it comes from

- Preferred reading (Wikipedia): <https://en.wikipedia.org/wiki/Propagation_of_uncertainty>
- Why it was selected: Gives the propagation formulas; the GUM is the official standard
- Source-register check date: 2026-11-30. Rights recorded by the register: CC BY-SA 4.0; open.
- Alternate reading: <https://www.bipm.org/en/committees/jc/jcgm/publications> (Copyrighted, free to read).

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **independent_uncertainty:** [section operations](../../../11_Error_Detection_and_Intellectual_Integrity/operations.py).

**Scope boundary:** first-order propagation, independent inputs only

[Repository map](../../../11_Error_Detection_and_Intellectual_Integrity/GITHUB.md) · [Original verification record](../../../verification_records/11_Error_Detection_and_Intellectual_Integrity/entries/11.05.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)


Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_diagnostic_no_default_truth: PASS
