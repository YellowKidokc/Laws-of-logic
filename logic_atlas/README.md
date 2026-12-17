# Atlas of Established Thinking Systems · Python + GitHub pack

**Start here:** `CATALOG.csv` opens in Excel. It keeps the exact 11-section order and all **146 entries** from the supplied list. Stable IDs (e.g. `01.04` for the Principle of Sufficient Reason) are the join keys for the other AI's source pack.

This pack has Python and repository references, **not** the parallel Markdown page archive. All 11 folders contain at least one tested implementation and a GitHub candidate map. **78 rows** have a scoped Python path or point to a shared prerequisite; that does not mean 78 standalone implementations. **68** are mapped but not implemented. See the scope column before using any result. No third-party code is copied into this pack. Candidate repos are not installed by the runtime.

## Run it

Extract the ZIP. From the Atlas root, use Python 3.10+ (on Windows `py -3` also works):

```text
python run_atlas.py
python run_atlas.py --list
python 01_Foundational_Logic/reference/run_logic.py
python verify_pack.py
```

The first command demonstrates one operation in each of the 11 folders. The reference command demonstrates 14 formal cases. To provide your own input, give either command a JSON pathname. The bundled `run_examples.json` and `01_Foundational_Logic/reference/examples.json` show the schemas. The JSON routes are allowlisted, not `eval`. Functions that require trusted Python callables, such as SCM structural equations, are programmatic rather than JSON routes.

`verify_pack.py` checks the SHA-256 list, runs 64 unit tests spanning both suites, and compares both example outputs to the frozen receipts byte for byte. Filenames and manifest are UTF‑8; byte checks assume the extracted originals (editing or line-ending conversion changes hashes). A matching digest verifies bytes against a retained list, not who authored the files or whether someone replaced both the program and the list.

Optional cross-check: `python verify_upstream.py` requires the three versions listed in `optional-oracle-versions.txt`; no package is installed automatically. **222 fixture comparisons matched** on the recorded environment: 216 with SymPy SAT, three with SciPy entropy, three with scikit-learn Brier score. It does not run all the candidates.

## Foundations: the line this pack draws

- **Formal consequence:** Given formal premises, a chosen logic, and a conclusion, the classical checker shows entailment, an actual countermodel, or that the premises themselves were inconsistent. The last case does not justify merging records.
- **Truth in a model:** Predicate, temporal and modal calculations say what holds *in a supplied model or trace*. They do not establish that this is the right model of the world.
- **Sufficient reason:** The optional condition “every contingent fact has an explanation” fails in a model where identity still holds. This distinguishes the assumptions; it is not a metaphysical disproof.
- **Evidence conflict:** A missing record is not false; two opposed reports are not grounds for inferring anything whatsoever. FDE represents positive and negative bits separately. Dempster–Shafer represents set-valued support and reports conflict; distinct sources are a requirement the code cannot establish.
- **Argument, retrieval, and choice:** Grounded acceptance is not verified truth, BM25 rank is not entailment, and optimality depends on supplied utilities. Keep these output types distinct.

## Merge and deduplicate

1. Put the other pack's Markdown under `<numbered folder>/sources/` or keep its names and create a crosswalk to this pack's `01.01`-style IDs. Do not overwrite `operations.py`, `registry.json` or `GITHUB.md` with a text explanation.
2. Keep separate records for a **claim**, its **formalization**, any **assumptions**, and a **source location** (URL/revision, heading/page, source family). A claim may have several formalisms and sources. Reused functions are referenced by ID instead of duplicated.
3. Verbatim matches can share a normalized formula; classical semantic equivalence can use `classical_equivalent` on a consistent context. Scope the equivalence to the logic, domain and assumptions tested. Do not merge empirical claims, independence labels or normative claims merely because their prose or symbols match.
4. Use a per-claim receipt: input ID/version + formula + scope/domain + assumptions + source locators + operation/version + verdict type and result + witness/counterexample where applicable. Preserve missing inputs and unsupported assertions explicitly. For an authentic immutable record, retain the checksum elsewhere or sign a pinned release.

The next useful integration is to encode a handful of **actual source claims** in this schema and replay them before adding another prover or combining evidence across sources. Start with two equivalent classical formulas, one only equivalent under an added assumption, and one assertion that needs a source rather than a proof.


## Contributing

[Contributor handoff: encoding and combining logic rules](CODEX_HANDOFF.md) describes the first pilot, assumption-removal tests, and useful run metadata.
