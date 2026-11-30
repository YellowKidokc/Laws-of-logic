# 11: GitHub reuse candidates

These are upstream candidates, not bundled dependencies or passed runtime checks.

| Folder | Reusable repos and narrow role | Do not claim |
|---|---|---|
| 11 Error detection/integrity | [Hypothesis](https://github.com/HypothesisWorks/hypothesis) for property-based tests; [OpenTURNS](https://github.com/openturns/openturns) for UQ; [MetroloPy](https://github.com/nrc-cnrc/Metrolopy) for propagation/units; [scikit-learn](https://github.com/scikit-learn/scikit-learn) for anomaly scoring and probability calibration. | Anomaly scores are not cause or wrongdoing; uncovering a counterexample is not proof a property always holds when none is found. Human adjudication remains for alleged bias and informal fallacies. |

**Executed comparison:** scikit-learn 1.8.0 `brier_score_loss` on three binary forecast fixtures. It checks a score, not the evidence provenance or calibration of any real model.
