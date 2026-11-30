# 06: GitHub reuse candidates

These are upstream candidates, not bundled dependencies or passed runtime checks.

| Folder | Reusable repos and narrow role | Do not claim |
|---|---|---|
| 06 Causality | [DoWhy](https://github.com/py-why/dowhy) (MIT) for model/identify/estimate/refute and graphical causal models; [NetworkX](https://github.com/networkx/networkx) for DAG machinery. | DAG shape does not validate arrows; association is not an intervention effect. Root cause, Five Whys and process tracing need investigative evidence. |
