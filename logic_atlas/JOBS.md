# Running an investigation

From logic_atlas, choose a fresh destination for each run.

```sh
python3 -B run_job.py psr_job.json job_packets/my-run
python3 -B packet_report.py job_packets/my-run
```

Copy psr_job.json to change the question and formal inputs. The question is a label.
Use the reference classical JSON syntax with at most 16 atoms per check.
05.01 checks the claim under the supplied axioms and facts. For an expected
entailment it also challenges the negated claim. Optional without_axiom keys
are zero-based indices of axioms to omit individually. Specify expected results
as entails, countermodel or vacuous_entailment. 01.02 tests the law of
noncontradiction on the claim independently of the job premises.

Each run stores input bytes, entry metadata and outcomes, summary counts
and SHA-256 hashes. An unexpected verdict leaves a packet and exits 1.
The second command rebuilds report.md using only the packet after checking
the evidence against manifest.json. Keep a trusted copy of the manifest
separately to detect replacement of both evidence and manifest.
The report is derived and excluded from the hashes. No online verification
or AI service runs during these deterministic controls.
