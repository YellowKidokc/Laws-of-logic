# Logic Atlas: handoff for Codex and other contributors

## What we are building

Turn the Thinking Systems Atlas into a library of executable reasoning checks. Each rule should say what it takes in, what it is allowed to conclude, and where it stops. The interesting work is combining rules: a trace should show which steps work together, which assumptions they share, and the first point where a conclusion no longer follows.

Start at [run status](run_status/START_HERE.md) and [the sourced entry library](entry_library/START_HERE.md). The current catalog has 146 entries across 11 sections: 54 with matching saved route evidence, 24 with a route but no matching receipt, and 68 mapped but not implemented. Those are **coverage categories**, not proof counts. Some routes share fixtures. The [27 suggested additions](entry_library/SUGGESTED_ADDITIONS.csv) are a separate backlog; don't count them as implemented or assume all are distinct.

## Start with one useful addition

Pick one of the 24 routes that needs a receipt. Use the existing Atlas ID and source entry. Give it a positive case, a counterexample or failure control, and a case with missing evidence. Then wire it into a small composition rather than immediately adding all 27 backlog candidates. Run the existing verifier from this directory with `python verify_pack.py`; keep the original checks and receipts intact.

For example, chain propositional modus ponens with a contradiction check. Given P and P → Q, record that the rule derives Q. If another supplied premise is ¬Q, report the conflict and identify where each premise came from. If P is missing, record that this rule did not derive Q; don't claim Q is false. A valid inference, the truth of its premises, and the consistency of the premise set are three different results. If the chosen logic permits explosion, make that a declared mode; do not silently use it as a repair for conflicting inputs.

Test composition in both directions where order matters. Remove each potentially load-bearing assumption and record what still runs, what breaks, and the first broken step. Keep statistical, causal, philosophical, and empirical judgments separate from formal validity. When crossing rule systems, require an explicit translation and test what information it preserves or loses. Mark non-executable steps as manual review instead of inventing a verdict.

## What a run should leave behind

Give each job its own folder. Prefer compact machine-readable receipts plus one plain-English summary. Capture a field if it helps someone reproduce, diagnose, compare, audit, or interpret the result.

| Record | What to capture |
| --- | --- |
| Identity and inputs | Schema version, run ID, Atlas and rule IDs, exact normalized inputs or a safe reference, source/revision and span for each premise when available. Keep supplied, assumed, and derived inputs distinct. |
| Environment and integrity | Code revision or SHA-256, input/configuration hashes, relevant runtime and dependency versions, and random seed if used. Bind results to the exact inputs; hashes establish sameness, not correctness. |
| Rule and scope | Logic or model, rule version, declared prerequisites, assumptions actually used, and explicit translation steps between rule systems. |
| Step trace | Ordered step IDs, parent dependencies, supplied facts or earlier outputs used, rule applied, result, and first failing step or counterexample when there is one. |
| Test and outcome | Expected vs observed result; positive, negative, missing-input, or assumption-removal control; verdict and reason. Keep failed, inconclusive, skipped, and not run distinct. An expected counterexample can be a passing test. |
| Rollup | Per-rule and per-composition coverage, distinct fixture IDs so shared tests aren't double-counted, and links to evidence and unresolved items. Include timings only when they help diagnose or benchmark. |

Use JSON for receipts and CSV for the rollup. Don't publish credentials, machine-local paths, private inputs, or bulky logs without a reason. Preserve both failures and passes and never label a whole entry verified just because a shared primitive ran. A reviewable contribution includes the code, the fixtures, a reproducible command, the new receipts, and a short note on what the result does and doesn't support.
