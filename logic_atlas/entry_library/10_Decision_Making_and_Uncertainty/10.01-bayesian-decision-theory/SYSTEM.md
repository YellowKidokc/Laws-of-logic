# 10.01 · Bayesian Decision Theory

10 Decision Making and Uncertainty · source ID TS-123

## The system

Bayesian decision theory updates prior beliefs with evidence, then compares expected losses or benefits of actions under the posterior.

## Where it comes from

- Preferred reading (SEP): <https://plato.stanford.edu/entries/decision-theory/>
- Why it was selected: SEP 'Decision Theory' covers expected-utility under subjective probability (Savage, Jeffrey)
- Source-register check date: 2026-11-30. Rights recorded by the register: Copyrighted, free to read; link only.
- Alternate reading: <https://en.wikipedia.org/wiki/Bayes_estimator> (CC BY-SA 4.0).

Source-register note: Overlaps Expected Utility Theory

## What the Atlas runs

The saved run matched a route. Examples and tests may be shared and do not verify this entire method.

- **expected_utilities:** [section operations](../../../10_Decision_Making_and_Uncertainty/operations.py).

**Scope boundary:** evaluate specified Bayes utilities; do not infer a utility model

[Repository map](../../../10_Decision_Making_and_Uncertainty/GITHUB.md) · [Original verification record](../../../verification_records/10_Decision_Making_and_Uncertainty/entries/10.01.json) · [Folder metadata](METADATA.json)

## Output and tests

[Machine-readable output](OUTPUT.json)

- [ATLAS-10](../../../verification_records/receipts/cases/ATLAS-10.json): recorded shared fixture.

```
{"A":2.0,"B":3.0}
```

Unit tests that actually called the matching route:
- atlas:test_sections.Operations.test_decision_criteria: PASS
