# 05: GitHub reuse candidates

These are upstream candidates, not bundled dependencies or passed runtime checks.

| Folder | Reusable repos and narrow role | Do not claim |
|---|---|---|
| 05 Mathematical/formal verification | Lean/mathlib for typed proofs; [cvc5](https://github.com/cvc5/cvc5) and Z3 for SMT; [TLC](https://github.com/tlaplus/tlaplus) (MIT) for state models; [NASA IKOS](https://github.com/nasa/ikos) for abstract-interpretation-based static analyses. | A solver output valid in one logic is not universal; bound, axioms, toolchain, and solver status must appear in receipts. |

**Executed comparison:** [SciPy](https://github.com/scipy/scipy) 1.17.0 `scipy.stats.entropy` on three discrete distributions. See `../verify_upstream.py`; no claim that the proof assistant candidates ran.
