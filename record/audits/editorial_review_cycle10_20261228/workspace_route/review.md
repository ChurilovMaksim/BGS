# Cycle 10: bounded source-linked verifier execution coverage

Exact local baseline `5bbecddfb512a07dfd8d392eca971bd70d043a2b`, Git tree `d5f3bce4d8f66d3af13db9feef25e0bb05051ff1`, public corresponding commit `b45bedd9f5c9da95173ebce711b46840fcdaa937` (identity supplied by integration lead). Git archive comparison independently hashes and compares **28,473 files, zero changes/missing/extra** before review patch. Full archive resides in isolated scratch on `/workspace/shared` because `/tmp` filled during initial extraction; incomplete extraction was safely removed. This does not affect scientific computation. Archive source provenance remains local `upstream_commit=null`; reproduce from the stated public baseline then apply two-file diff.

All 215 previously unclassified candidate source SHA-256s match preceding audit exactly (`current-static-census.json`). Of these, 20 demonstrated standalone finite root programs are source-linked, no prior filename invocation references (`selected-prior-reference-map.json`), with bounded low-dimensional integer/rational arithmetic, fixed toy model matrices and/or modest deterministic floating diagnostics, no heavy raw generator and no runtime source mutation. Their exact 17 distinct linked claims are all already proved in their stated scopes; recorded statements and primary source hashes in `target-claim-census.json`, `target-source-digests.json`. Nothing promoted, no assertion of whole analytic proof/Lean proof or full fixed-pin BGS closure. No fatal proof defect, counterexample, new hard-coded source path, or actual output-contract bug established in selected scope. The previous named-output guard is retained byte-for-byte outside the explicit list change. The production code only dispatches predetermined output names/arguments under logs; hypothetical malformed external paths are not an actual invocation flaw demonstrated here.

Coverage fix: add exactly 20 explicitly reviewed root names to existing guarded root set; all 20 must remain present, linked to registry, and discoverable. Discovery 1243 → 1263, unresolved prior candidate set 215 → 195. Remaining 195 not presumed runnable or wrong; inspect before adding. Two patch files `computations/maintenance/verify_workspace.py` (base SHA `7cc8051b66e7862a9e99ae2975307aab17c8c56b2923e25339ca0c34efcc3ccf`, result `7371235598a06f4b56caf07fe4ccc76ab253751890ea2ad8f0f6178e83428dd7`) and `computations/maintenance/tests/test_reviewed_root_workspace_coverage.py`. Archive exact changed files only these two, no additions; `patched-source-delta.json`. No existing mandatory checks removed or weakened. No broad computation CI executed, no heavy producers.

Direct bounded replay, normal **20/20 PASS** 25.954 s wall, per-target max 90 s, pinned ordinary requirements Python 3.12.16. Optimized **20/20 expected**: 18 explicit optimized rejection, 2 (prime aggregate and all-power Weyl axes) pass with identical stdout byte hashes. Direct source/output SHA, exit, runtime and complete stdout/stderr in `normal.jsonl` and `optimized.jsonl`. Production workspace focused route using existing output-artifact guard **20/20 PASS** in 28.146 s, exact source tree unchanged both hashes `2473f54eb5df2e30107d93bb627c4118c7eede12c6a032575f6fb079c5acf711`. All 20 source and output log hashes match direct output byte-for-byte. These new root controls are stdout-only, not falsely required to emit a named file. Actual artifact guard regressions pass 4/4, reviewed root 2/2, workspace sources 12/12, dependent replay 3/3. Initial launcher `/usr/bin/time` unavailable and misnamed test selector produced no tests; both initial diagnostic logs retained and corrected actual commands succeeded (not counted as tests). `workspace-replay.json.gz` native full receipt and `patched-archive-manifest.json.gz` authenticate all source bytes; separate compact summary and actual workspace logs included.

Reproduction after applying patch to exact baseline: `python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90`; repeat with `--optimized` to check explicit rejection semantics. Generate archive source manifest with `python computations/maintenance/workspace_sources.py --output /path/to/manifest.json` outside root. Execute `python computations/maintenance/verify_workspace.py --archive-manifest /path/to/manifest.json --build /path/to/build --logs /path/to/logs --output /path/to/receipt.json --workers 2 $(sed 's/^/--only /' selection.txt)`; root must be a non-Git archive. Four targeted suites discovery as in filenames under `computations/maintenance/tests/`. Do not count this as full suite or Lean validation.

## Actual selected controls

| Root | Seconds | Optimized outcome | Claim IDs |
|---|---:|---|---|
| `replay_native_all_power_weyl_axes.py` | 0.029 | PASS same stdout | BGS-TRACE-782 |
| `replay_prime_aggregate.py` | 0.068 | PASS same stdout | BGS-TRACE-462 |
| `verify_grothendieck_hard_monitor_exact_power_moments.py` | 0.218 | explicit rejection | BGS-TRACE-1856 |
| `verify_native_clustered_full_prefix.py` | 0.058 | explicit rejection | BGS-TRACE-1863 |
| `verify_native_dense_sphere_and_fejer.py` | 0.152 | explicit rejection | BGS-TRACE-1862 |
| `verify_native_magnetic_scalar_strict_decay.py` | 1.030 | explicit rejection | BGS-TRACE-1610 |
| `verify_native_positive_density_clustered_carry.py` | 0.943 | explicit rejection | BGS-TRACE-1863 |
| `verify_neumann_complete_channel_absolute_pin.py` | 0.146 | explicit rejection | BGS-TRACE-1797 |
| `verify_neumann_conditioned_moment_entropy.py` | 0.288 | explicit rejection | BGS-TRACE-1796 |
| `verify_neumann_first_clock_half_character.py` | 0.036 | explicit rejection | BGS-TRACE-1784 |
| `verify_neumann_large_beta_layer_cake.py` | 3.215 | explicit rejection | BGS-TRACE-1800 |
| `verify_neumann_marginal_escape.py` | 0.401 | explicit rejection | BGS-TRACE-1762 |
| `verify_neumann_native_bounded_schmidt_collective_gap.py` | 0.445 | explicit rejection | BGS-TRACE-1813 |
| `verify_neumann_native_bounded_schmidt_quadratic_compression.py` | 2.799 | explicit rejection | BGS-TRACE-1813 |
| `verify_neumann_native_broad_monitor_exact_logarithmic_leakage.py` | 0.960 | explicit rejection | BGS-TRACE-1801 |
| `verify_neumann_native_compatible_charged_hilbert_schmidt.py` | 0.228 | explicit rejection | BGS-TRACE-1815 |
| `verify_neumann_native_gibbs_homoclinic_conditional_net.py` | 0.146 | explicit rejection | BGS-TRACE-1819 |
| `verify_neumann_native_projective_anchor_product.py` | 0.125 | explicit rejection | BGS-TRACE-1811 |
| `verify_neumann_native_projective_anchor_product_independent.py` | 1.904 | explicit rejection | BGS-TRACE-1811 |
| `verify_neumann_pair_clock_window.py` | 12.677 | explicit rejection | BGS-TRACE-1810 |
