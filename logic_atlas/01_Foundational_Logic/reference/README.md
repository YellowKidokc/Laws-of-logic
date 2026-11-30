# Executable reference semantics

Run on Python 3.10+ with no downloads or third-party packages. Open a terminal in this folder:

```console
python run_logic.py
python -m unittest discover -v
```

On Windows, replace `python` with `py -3` if needed. To evaluate a request, use `python run_logic.py examples.json`, or copy one object from that file into your own request JSON file and pass its path. No JSON input is executed as code. This prototype is for small local inputs, not a public-facing service.

## Do not collapse the outputs into “true”

| Mode | Operation and correct interpretation |
|---|---|
| `classical` | Exhaustive entailment over Boolean valuations of at most 16 atoms. `countermodel` gives a valuation where all premises hold and the conclusion fails. `vacuous_entailment` marks inconsistent premises: no satisfying assignment existed. An ordinary `entails` says there was at least one premise-satisfying assignment as well as no countermodel. |
| `finite_fol` | Checks a **closed sentence in one supplied finite structure**. Its falsity supplies a countermodel to universal validity if the model meets the premises; truth in that model alone proves no universal claim. The language has constants, relations, equality, and quantifiers, no general function terms. Equal constants may denote the same object. The domain is nonempty and relation extensions are exhaustive: omission is false *in that structure*, not in the world. |
| `fde` | First-Degree Entailment with explicit positive and negative bits. `both` and `neither` are different; designated values are those with the positive bit. Exhaustive enumeration is capped at eight atoms and covers only negation, conjunction and disjunction. This is one paraconsistent logic, not a summary of every paraconsistent or relevance logic. |
| `modal` | Computes `box` and `diamond` against the supplied accessibility relation, using classical Boolean connectives at each world. Empty successor sets make box vacuously true and diamond false. Nothing forces frames to satisfy T, S4 or S5; this model evaluator is not a modal-validity checker. |
| `intuitionistic` | Forces a formula on a supplied finite preorder with upward-persistent atoms. Implication looks at all extensions, including the current world. “Not forced here” does not mean “its negation is forced here.” Give the whole preorder, not just immediate edges. |
| `temporal` | Linear temporal logic over a **supplied finite trace** with strong next/strong until. At the endpoint `X φ` is false. Not infinite-trace LTL, branching-time model checking, or a claim about what will happen beyond the last observation. |
| `grounded` | Least fixed point of Dung's defense operator on a supplied finite attack graph. Returns in, out, undecided, and rounds. “In” means accepted under grounded semantics on that graph, not fact-checked or proven true. |
| `belief_bounds`, `dempster_combine` | Exact rational masses, belief and plausibility on an explicit finite frame. Assigning mass to a set supports the set without dividing that mass into individual outcomes. Combination reports the pre-normalization conflict and requires an explicit attestation that the bodies of evidence are distinct; the code cannot verify this. Rejects total conflict. Do not combine two paraphrases of the same source as independent evidence. |
| `fca` | Derives a closed attribute set and its objects in one fully specified binary context. An empty extent closes to all attributes by vacuity, not by actual examples. This is closure, not a full lattice enumerator, learned implication or truth judgment. |

The Principle of Sufficient Reason is **not** enabled as a theorem or default rule. The example checks one possible restricted formulation, “Every contingent fact has an explanation,” in an interpretation with a contingent fact but no explanations. This shows that the chosen statement does not follow from pure logic; it does not settle the principle’s metaphysical truth. The example does not choose a definition of explanation for you.

## Formula grammar

- Propositional atoms: `["atom", "P"]`; connectives: `not` (unary), `and`, `or`, `implies`, `iff` (binary).
- First-order: `["eq", term, term]`, `["rel", "Symbol", [term, ...]]`, `["forall", "x", formula]`, `["exists", "x", formula]`. A term is `["var", "x"]` or `["const", "c"]`. Declared relation arity and membership are enforced. First-order connectives are the same as classical; use a nullary relation rather than `atom`.
- Modal: add `box`, `diamond`, both unary.
- Temporal: add `X` (next), `F` (finally/eventually), `G` (globally), all unary, and `U` (strong until), binary.

## Source notes

- Foundational logic: [Open Logic Project](https://openlogicproject.org/), [Logic and Proof](https://leanprover-community.github.io/logic_and_proof/); semantic differences can be reviewed in the folder’s GITHUB.md and registry.json.
- [Dung's 1995 paper](https://www.sciencedirect.com/science/article/pii/000437029400041X): defense/acceptability characteristic function and grounded extension; this prototype labels what the grounded extension attacks as out.
- [Shafer and Logan on belief functions and Dempster's rule](https://glennshafer.com/assets/downloads/articles/article29_dempster.pdf): set masses, belief/plausibility and normalized combination.
- FCA computes the attribute double-derivation operation of a formal context. It records no claim about causal force or reliability of the supplied incidence table.

## What to add next

Extend the scoped ranked revision and positive support tracker in folders 02 and 08 separately: AGM revision under stated postulates and change policy, TMS with source IDs, explicit justifications and withdrawal propagation. Add adapters for SAT/SMT or a proof assistant rather than stretching the finite prototype into a general theorem prover. Extend the schema by placing observational status and normative claims in distinct fields. The receipt labels above deliberately distinguish model-relative truth, consequence, argument acceptance, evidence bounds, and classification.
