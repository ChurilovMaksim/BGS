# Cycle 11: bounded source-linked verifier and transitive route coverage

Exact local source `71785ccc2c249b7c6bd2644501d942fb7fe65dd4`, Git tree `4850f6f1ada9c1cccac6a387b8907bdb08b42c68`, corresponding public commit `590eac6dc659753808d9e300bc09e9ab3db1b62f` (supplied by integration lead). Independently compare exact Git archive to isolated scratch: **28,560 files**, zero changed/missing/extra before patch. All 195 prior unclassified root-source SHA-256s match preceding scope; no stale prior source assertion. Prior executable filename references for the selected 20 direct roots were empty. No heavy raw or full computation launched, no shared checkout edits.

The 20 bounded directly linked scripts pass normal **20/20** (17.718s wall), optimized **20/20 expected** (18.123s wall: 17 byte-identical successful explicit guards, 3 explicit refusal of assertions-disabled interpreter). Actual production `verify_workspace` focused archive run **20/20 PASS** 23.998s wall, same output SHA as direct for every row, exact source tree unchanged (`30fe4b39b4c54a96f5bb18ff8ffc70d8eed613ecccd6401ccdd0d43134f8cfd5` before and after). Default ordinary pinned runtime; source/output/log/exception/exit/wall records. Tests: reviewed-coverage 2/2, named-artifact output 4/4, sources 12/12, dependent replay 3/3. No broad CI/Lean suite executed. Direct controls are exact modular/rational finite support/clock, dark-sector selected bounds, finite CUE Fourier hard-sector, or smaller finite numerical comparators as script labels; no full original-map/raw asymptotic conclusion.

## Concrete transitive coverage and failure propagation

In addition to 20 direct roots, the `replay_native_41_dark_three_switch_certified.py` route executes four previously unclassified top-level modules: `replay_native_41_dark_three_switch_undressed` (imports two-switch leading, which imports census); `replay_native_41_dark_two_switch_leading`; `replay_native_41_dark_cycle_census`; and `replay_native_41_dark_two_switch_certified` (also imports leading). These modules really execute their mathematical guards at import time, not merely define functions. Exact profile call/return events for all four modules with source hashes and successful completion recorded by `profile_dark_imports.py` (8.383s) / `dark-import-execution.json`. No redundant direct registration needed. Two additional direct routes (dark cycle literal attenuation and two-switch phase split) also invoke parts of this chain.

Adversarial falsification in private copies: change actual dark census prime parameter `P=41` to `P=43`, then invoke full certified three-switch root. It exits nonzero with `ArithmeticError: sqrt lift` both normal and optimized, proving imported check failure propagates to the discovered direct root despite suppressed stdout (`dark_dependency_negative.py`, `dark-dependency-negative.json`). Three direct real-input/criterion mutations independently reject: bad split square root seed in n33 signed undressed deficit; false clock-peak parameter in Blaschke void; wrong protected-parity exact census count. Both normal and optimized fail as specified (6/6 plus 2/2 transitive mutation controls; no maintained source changes). No actual fail-open, fatal mathematical defect or counterexample in checked scope; do not elevate these negative tests into proof of analytical claims.

## Minimal coverage correction

Only `computations/maintenance/verify_workspace.py` +20 explicit standalone roots and `computations/maintenance/tests/test_reviewed_root_workspace_coverage.py` (+20 expected subset). Exact baseline checker SHA `7371235598a06f4b56caf07fe4ccc76ab253751890ea2ad8f0f6178e83428dd7`, patched `950369432c1ddf29888cc94e77b9fba882dcfb47e13631902feb85f6642916ea`. Source delta proves exactly these two files changed, no additions. No prior mandatory check/timeout/output-artifact gate altered. Direct discovery 1263→1283; actual unclassified count 195→171 (20 new roots + four newly proven transitive execution routes). Do not presume remaining 171 programs broken or safely runnable; inspect before registration. 17 unique registry claims, all existing `proved` scope, including dark cycle/certified switch and n33 finite deficit; no promotion. Claim/source SHA bindings in `target-claim-census.json`, `target-source-digests.json`. Exact public-source proof scope remains unchanged.

Reproduce: apply `reviewed-roots.patch` to the exact public baseline archive; `python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90` and repeat `--optimized`; `python profile_dark_imports.py --root /path/to/source --output dark-import-execution.json`; `python negative_controls.py --root /path/to/source --output negative-controls.json`; `python dark_dependency_negative.py --root /path/to/source --output dark-dependency-negative.json`. Produce local manifest with `python computations/maintenance/workspace_sources.py --output /path/to/manifest.json`; `python computations/maintenance/verify_workspace.py --archive-manifest /path/to/manifest.json --build /path/to/build --logs /path/to/logs --output /path/to/receipt.json --workers 2 $(sed 's/^/--only /' selection.txt)` from non-Git archive. Full compressed native receipt and manifest provided (`workspace-replay.json.gz`, `patched-archive-manifest.json.gz`, manifest digest `06df79ba9daaf7c7132a9dc670f88d133de55ecb8bfd80d6de5cc2353941916f`). This is scoped execution coverage, not publication-grade recertification of the entire corpus.

## Actual selected controls

| Root | Seconds | Optimized outcome | Claim IDs |
|---|---:|---|---|
| `native_n33_signed_undressed_deficit_exact_replay.py` | 0.039 | PASS same stdout | BGS-TRACE-1107 |
| `replay_block_shift_ward.py` | 0.600 | PASS same stdout | BGS-TRACE-471 |
| `replay_edge_shared_erasure.py` | 0.211 | PASS same stdout | BGS-TRACE-431 |
| `replay_native_41_coarse_prefix_modular_phase.py` | 0.099 | PASS same stdout | BGS-TRACE-818 |
| `replay_native_41_dark_cycle_literal_attenuation.py` | 0.101 | PASS same stdout | BGS-TRACE-821 |
| `replay_native_41_dark_three_switch_certified.py` | 2.351 | PASS same stdout | BGS-TRACE-822 |
| `replay_native_41_dark_two_switch_phase_split.py` | 1.976 | PASS same stdout | BGS-TRACE-822 |
| `replay_native_41_full_residue_literal_n32.py` | 0.108 | PASS same stdout | BGS-TRACE-820 |
| `replay_native_41_full_residue_near_swap_order.py` | 0.677 | PASS same stdout | BGS-TRACE-820 |
| `replay_native_41_full_residue_spin_quartic.py` | 0.489 | PASS same stdout | BGS-TRACE-820 |
| `replay_native_all_power_reflection_cubic.py` | 0.043 | PASS same stdout | BGS-TRACE-779 |
| `replay_native_first_shell_schur.py` | 0.509 | PASS same stdout | BGS-TRACE-451 |
| `replay_native_radial_parity_joint_independent.py` | 4.634 | PASS same stdout | BGS-TRACE-459 |
| `verify_blaschke_sharp_void.py` | 0.040 | PASS same stdout | BGS-TRACE-1138 |
| `verify_cue_fourier_hard_reference.py` | 3.201 | PASS same stdout | BGS-TRACE-1124 |
| `verify_long_clock_gaussian.py` | 0.351 | PASS same stdout | BGS-TRACE-789 |
| `verify_macroscopic_coarse_commutant.py` | 0.082 | PASS same stdout | BGS-TRACE-790 |
| `verify_neumann_native_nonpair_leaf_line_porosity.py` | 0.236 | explicit rejection | BGS-TRACE-1816 |
| `verify_neumann_native_second_clock_protected_parity.py` | 0.040 | explicit rejection | BGS-TRACE-1799 |
| `verify_neumann_native_sum_graph_monitor_rank.py` | 1.866 | explicit rejection | BGS-TRACE-1818 |
