# Cycle 7 — root verifier discovery and default-route audit

Public baseline commit `5a5f00d2be7b18657c29c823f2ba27ffdbf480cb` (same verified tree), independently frozen local commit `2c6bd4c9a07c81d85ff4a4b55894adf0d40d568f`, tree `40cf8c922b10263f17b0741b0835071a6fa61618`. Git archive into isolated scratch. `baseline-files.sha256.gz` pins 28,308 regular baseline files; post-patch archive stream comparison records precisely three modified files and one added test, none of the 12 scientific scripts altered. No shared checkout or CI workflow edited; all changes in `patch/` are ready for integration, with focused actual workspace execution evidence.

## Structural route census

- Current `record/claims.json` has 2014 unique verifier links of all file types, 1790 Python. Root `computations/verification/*.py`: 1588 files, 1193 selected by existing `is_root_python_check`, 395 not selected. Of 1397 claim-linked root Python scripts, 1037 selected, 360 not. Of these 360, 68 literal workflow references (not all necessarily commands), 18 already executed in the prior 48-script cycle5/6 lane; seven explicit workflow loop expansions identified, none among these 360. Therefore **274** linked root direct-route candidates before new patch, not a count of proved/unproved assertions or a guarantee that every candidate has never run. Some may be library fragments, archives, or invoked indirectly. `root-linked-omissions-candidates.json` contains exact paths/SHAs/claim IDs; `root-discovery.json` records direct root, workflow, registry, and historical receipt route sets. Current --all --list historical selection has **326** script entrypoints, unchanged from prior current snapshot and validated without execution.
- Outside root: 393 linked Python paths; 7 directly covered by unit-test discovery, 1 covered by historical receipt selection and the preceding lane, leaving 385 not mapped to known direct paths (largely frozen line*/evidence programs, imported finite controls, and nested scripts). These are intentionally **unclassified**, not an assertion of 385 missed executions. Do not run blanket dense paths or infer proof status from route census.
- For all 12 selected root omissions, searched maintained Python/shell and workflow contents by exact filename stem. No executable reference was found; one occurrence is a comment referring to a separately certified interval (`native_all_vertical_midpoint_exact.py:14`). Root discovery excluded them and they were absent from previous receipt selections/replays. Actual source inspection: finite exact rational/character arithmetic, bounded toy matrices (16-dimensional weighted cylinder and 49-dimensional Green commutator check), and seeded finite NumPy FFT panel at dimension 1681. None is a raw dense certificate producer. All scripts run as top-level entrypoints without CLI requirements.
- General default-CLI check: AST census identified 24 discovered scripts with required argparse inputs. Existing workspace dispatch handles these through declared paths/args or the intentionally deferred certificate checker. Only one discovered maintained helper contains `print_help`: `legacy_receipt_replay.py:59`; called with no selectors by the old workspace driver, it printed usage and returned 0, recording a meaningless pass. New explicit `--all --list` route validates all 326 historical script references without starting historical computations. Existing `--list` route of optional curated launcher remains unchanged.

## Fresh selective execution

- Normal direct execution of the 12 selected omitted roots: **12/12 PASS**, 5.755 s wall (one thread, Python 3.12.16). Output/error SHA and exact code digests in `normal.jsonl`. Full `-O` control: eleven explicit-check scripts return 0 with byte-identical stdout hashes, one assertion-dependent `verify_native_green_optimal_lie.py` explicitly rejects as expected, overall 12/12 expected behaviors, 6.444 s wall. No failed mathematical check and no heavy raw generator.
- 32 distinct trace claim IDs are linked; primary source SHA and registry boundary are preserved in `target-claim-census.json`. All 32 already `proved` in stated scopes. This only advances reproducibility/execution coverage; finite script runs are not full analytic/Lean proofs, not direct fixed-map limit evidence, and no promotion follows.
- Patched `verify_workspace --archive-manifest --only` actual execution: **13/13 PASS** (12 new bounded entrypoints plus full historical metadata selection), source tree unchanged. `workspace-replay.json.gz` holds complete native workspace receipt, `workspace-replay-summary.json` compact excerpt, `workspace-logs/` actual logs. `patched-archive-manifest.json.gz` is exact patched scratch manifest, upstream commit null as required by archive tool; no Git identity inferred. Old 12 Hilbert standalone controls untouched. New explicit reviewed set adds 12 to discovery, reduces static 274 candidates to 262, and makes their missing files fail closed. Current CI existing full workspace command will naturally pick these up after integration; no blanket discovery change and no weakening.

## Minimal patch and regression tests

Four files under `patch/`:
1. `computations/maintenance/verify_workspace.py` — reviewed explicit standalone set, fail-close missing files, `legacy_receipt_replay --all --list` routing.
2. `computations/maintenance/tests/test_workspace_sources.py` — scoped fixture patches separate standalone sets, validates production missing-file guard and actual helper arguments.
3. `computations/maintenance/tests/test_dependent_replay.py` — synthetic miniature fixture excludes actual reviewed standalone names (does not change production gate).
4. `computations/maintenance/tests/test_reviewed_root_workspace_coverage.py` — checks 12 intended names remain claim-linked, present, and actually discovered.

Unit tests: workspace sources 12/12 PASS, dependent replay 3/3, new coverage 1/1, original Hilbert coverage 1/1, legacy selector 2/2, curated 2/2. Full original CI was not rerun in isolated scratch; integration must use exact-head mandatory CI as before.

To reproduce the structural census, use `route_audit.py --root /path/to/source --prior root-discovery.json --out route-census.json` (run against frozen baseline for old counts, patched successor for new). Direct finite controls: `python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90`, or `--optimized` for guard behavior. Use reviewed normal root entrypoints, avoid selecting raw dense producers. The 262 remaining candidates require independent classification, no automatic execution or omission inference.

## Per-script execution

| Root script | Normal exit | Seconds | Optimized | Linked claims |
|---|---:|---:|---|---|
| `computations/verification/native_all_rank_tail_transfer_exact.py` | 0 | 0.920 | same stdout SHA | BGS-TRACE-1024, BGS-TRACE-1025 |
| `computations/verification/native_all_vertical_midpoint_exact.py` | 0 | 0.049 | same stdout SHA | BGS-TRACE-1031, BGS-TRACE-1033, BGS-TRACE-1039 |
| `computations/verification/native_caustic_echo_arithmetic_exact.py` | 0 | 1.038 | same stdout SHA | BGS-TRACE-1030, BGS-TRACE-1033 |
| `computations/verification/native_far_generic_green_exact.py` | 0 | 0.050 | same stdout SHA | BGS-TRACE-1049, BGS-TRACE-1051, BGS-TRACE-1056 |
| `computations/verification/native_fine_block_residue_exact.py` | 0 | 0.308 | same stdout SHA | BGS-TRACE-1036, BGS-TRACE-1037, BGS-TRACE-1046 |
| `computations/verification/native_four_cycle_spline_cutoff_exact.py` | 0 | 0.750 | same stdout SHA | BGS-TRACE-1022, BGS-TRACE-1025, BGS-TRACE-1036 |
| `computations/verification/native_near_block_noise_kinetic_exact.py` | 0 | 0.292 | same stdout SHA | BGS-TRACE-1041, BGS-TRACE-1042, BGS-TRACE-1043, BGS-TRACE-1044, BGS-TRACE-1054 |
| `computations/verification/native_principal_caustic_slopes_exact.py` | 0 | 0.050 | same stdout SHA | BGS-TRACE-1029, BGS-TRACE-1031 |
| `computations/verification/native_uncharged_full_cue_limit.py` | 0 | 0.110 | same stdout SHA | BGS-TRACE-1026, BGS-TRACE-1046 |
| `computations/verification/native_uncharged_hall_littlewood_exact.py` | 0 | 0.579 | same stdout SHA | BGS-TRACE-1048, BGS-TRACE-1053 |
| `computations/verification/native_vertical_caustic_fejer_exact.py` | 0 | 0.052 | same stdout SHA | BGS-TRACE-1027, BGS-TRACE-1029, BGS-TRACE-1038 |
| `computations/verification/verify_native_green_optimal_lie.py` | 0 | 1.501 | explicit rejection | BGS-TRACE-1599, BGS-TRACE-1602, BGS-TRACE-1603, BGS-TRACE-1604, BGS-TRACE-1605, BGS-TRACE-1607, BGS-TRACE-1608, BGS-TRACE-1612 |

Full maintained-code assertion-policy static coverage also passed, exit 0; this tests assertion-entry guard policy, not mathematics.

The full exact evidence bundle (including source manifests, route census, the four patch files, actual focused runner receipt, normal and optimized runs and test logs) is `evidence.tar.gz`. Extract into a fresh directory, then run `sha256sum -c SHA256SUMS` there. The summary and target list beside the archive are reading copies.
