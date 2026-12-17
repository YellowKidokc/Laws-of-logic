# Thinking Systems Atlas | Verification report

Run: 2026-12-17T18:45:23.798402+00:00

All **64** bundled unit tests passed on the copied Atlas. The **11** system demos and **14** formal reference examples reproduced their frozen outputs. The checksum check covered **61** original files.

The 11 systems have **146** individually indexed records: **78** with a scoped Python path or shared function and **68** mapped only. **54** entries match at least one observed route or demo; a shared check can attach to several entries, so that is not a count of independent proofs.

## How to read this report

Open [ALL_ENTRIES.csv](ALL_ENTRIES.csv) in Excel. Each row links by relative path to exact metadata: scope, implementation status, source map, fixture IDs, and observed test calls. Results below distinguish a passed unit test from a correct countermodel, an unimplemented entry, and a broader claim not tested.

| System | Entries | Scoped/shared | Mapped only | Matched route evidence |
|---|---:|---:|---:|---:|
| [01 Foundational Logic](01_Foundational_Logic/SYSTEM.md) | 16 | 14 | 2 | 14 |
| [02 Epistemology](02_Epistemology/SYSTEM.md) | 12 | 4 | 8 | 4 |
| [03 Methods of Reasoning](03_Methods_of_Reasoning/SYSTEM.md) | 13 | 7 | 6 | 3 |
| [04 Scientific Methodology](04_Scientific_Methodology/SYSTEM.md) | 15 | 6 | 9 | 4 |
| [05 Mathematical and Formal Verification](05_Mathematical_and_Formal_Verification/SYSTEM.md) | 14 | 7 | 7 | 4 |
| [06 Causality](06_Causality/SYSTEM.md) | 11 | 6 | 5 | 5 |
| [07 Argumentation](07_Argumentation/SYSTEM.md) | 13 | 5 | 8 | 2 |
| [08 Knowledge Organization and Information Retrieval](08_Knowledge_Organization_and_Information_Retrieval/SYSTEM.md) | 15 | 6 | 9 | 4 |
| [09 Systems Thinking](09_Systems_Thinking/SYSTEM.md) | 13 | 5 | 8 | 4 |
| [10 Decision Making and Uncertainty](10_Decision_Making_and_Uncertainty/SYSTEM.md) | 12 | 8 | 4 | 5 |
| [11 Error Detection and Intellectual Integrity](11_Error_Detection_and_Intellectual_Integrity/SYSTEM.md) | 12 | 10 | 2 | 5 |

## What counted as evidence

A demo is matched to an Atlas route by section and operation, or to a reference route by mode. Unit tests were linked only when the listed section function was actually called; those links do not establish that every entry-specific interpretation was tested. A repository in a source map is not an installed dependency. Optional upstream comparisons were not rerun here; the original package's historical upstream receipt is unchanged.

## Rebuild

From a directory outside the source tree, run:

    python generate_records.py PATH_TO_LOGIC_ATLAS

The generator verifies the original hash list, replays tests in a temporary copy, and refuses to overwrite an existing verification_records folder. Original sources, tests, README, and hashes are unchanged. Use a fresh copy for another run.
