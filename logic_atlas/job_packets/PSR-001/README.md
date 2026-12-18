# What follows from sufficient reason?

Assume one fact is contingent and every contingent fact has an explanation.
The example derives that this fact has an explanation. It cannot establish
uniqueness. A valuation with contingency and explanation true and uniqueness
false satisfies both premises. Removing either premise also breaks the
original inference. Adding a denial of explanation produces inconsistent
premises, so the resulting entailment is vacuous. The baseline succeeds again
after the controls.

This pilot uses the Atlas 01.04 theme and a single propositional instance.
The four web controls reproduce the expected Boolean entailment answers from
[SymPy test_entails](https://github.com/sympy/sympy/blob/1.14.0/sympy/logic/tests/test_inference.py).
They test logical form only. The philosophical premise remains an assumption.

From logic_atlas, use fresh output paths for each run.

```sh
python3 -B 05_Mathematical_and_Formal_Verification/05.01_axiomatic_method/operation.py /tmp/psr-run
python3 -B collect_job.py /tmp/psr-run /tmp/psr-packet
python3 -B -m unittest -v test_axiomatic
```

The optional second test uses SymPy to check every verdict and witness.
