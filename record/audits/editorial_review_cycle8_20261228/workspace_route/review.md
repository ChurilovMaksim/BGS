# Cycle 8 — second bounded root verifier discovery tranche

Public baseline `8032e4f0914327e899f6d11f877c5002f508258b` (same tree supplied by integration root), independently frozen local commit `69448669c6fafc1e08ba616d9010aaff4a1b0507`, tree `c2aa6ab7b40ea75f1de7fabb7c493585fcc83689`. Entire Git archive copied to isolated scratch. `baseline-files.sha256.gz` pins all 28,345 baseline regular files; post-patch independent archive-stream comparison records precisely three expected modified files, no additions. Existing workflows, sealed evidence, and proof source files unchanged; no shared checkout edited.

## Candidate selection and route proof

Static census confirmed 262 root-linked direct-route candidates remaining from cycle7. Selected 19 potentially high-value root scripts and searched exact filename stems across maintained Python/shell files and workflow YAML. `replay_native_balanced_area_entropy.py` is already invoked by `computations/maintenance/tests/test_native_balanced_area_entropy.py:8,13–16` (normal and -OO, exact expected bytes; `.github/workflows/ci.yml:74` unittest discovery); we did not add or execute it as an omitted root (the existing unittest route already covers it). Remaining 18 had **no invoking or other filename-stem references** in searched maintained code/workflows, were omitted by existing root sentinel detection and absent from previous receipt lane. `target-code-references.json` records this census, including the excluded script. Scope is direct routes; this cannot exclude every conceivable dynamic import or externally run script.

Source inspection found bounded fixtures only: modular/character arithmetic, exact rational and combinatorial checks, small finite symbolic matrices, seeded small floating/higher-precision controls (largest high-precision dense bare metaplectic *toy* dimension 21, small 41-dimensional Krylov examples, 40-node Nyström quadrature, finite Fourier panels and 100,000-term scalar mgf sum). These are not native dense raw producers or complete statistical limit proofs. Imports are exclusively stdlib plus ordinary pinned requirements NumPy, SciPy, SymPy and mpmath (exact versions in `versions.json`), no new dependency needed. No output source mutation; profile verifier reads one maintained theorem source via corrected root path, edge-prediction script reads its own bytes solely to print SHA. `targets-original.json` pins all 19 original code hashes/imports, `targets.json` pins 18 selected sources with the one path-only change explicitly recording old/new SHA.

## Actual reproducibility defect and minimal repair

`computations/verification/verify_neumann_profile_rigidity_independent.py:13` used a developer-specific `/tmp/bgs-neumann` default. Clean frozen archive default command returned 1 with FileNotFoundError for `mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md` (preserved stderr). Its explicit argument already supported a valid root. No frozen-evidence or historical-audit hash reference to this maintained script was found; change only default root resolution to `Path(__file__).resolve().parents[2]`, retaining explicit root argument. No algebra or test altered. Original exact code SHA `0d4144e6df89169a5bd5767c91a983604a85be1b61a99cb4dfbfc3901e3d07aa`, corrected SHA `44432bf014b8a86ef4a77c7ac7435298c82f78a0c61f22d4f9a4b072b1de9148`; exact input theorem source SHA `bc665ef7f507d20026532efe013138084088a60a170d8b29f0a6093b7a089ff3`. The original script invoked with explicit frozen root passes and stdout hash exactly equals corrected default; actual outputs preserved. Regression test invokes default and explicit paths from unrelated temporary working directory, requires same PASS stdout and rejects invalid explicit root. This is a portable path repair, not scientific claim failure.

## Fresh selective execution

- **18/18 normal PASS**, process exit 0, 25.592 s wall, no stderr and no timeouts. Direct run declared 90 s per script, single threads, Python 3.12.16, ordinary pinned requirements, explicit `SYMPY_GROUND_TYPES=python` (the ordinary default without Flint). `normal.jsonl` contains exact per-script code/output/error SHA, elapsed, status and full logs.
- **18/18 optimized expected outcomes**, exit 0, 2.361 s wall. Thirteen scripts explicitly reject optimized execution, five no-assert explicit checks execute with byte-identical normal stdout SHA. This includes an explicit no-assert guard that intentionally rejects optimization; no assertion is silently stripped. Two SymPy finite-field joint-alternative scripts also tested independently under ordinary default and optional Flint auto-backend; all four variant executions exit 0. No package installation or heavy computation performed.
- Patched existing `verify_workspace` focused `--archive-manifest --only` execution, ordinary pinned requirements without setting SymPy ground type and no optional Flint: **18/18 PASS**, exit 0, overall wall 40.791 s (includes source hashing and toolchain probes), source_tree_unchanged=true. All 18 native workspace output hashes exactly match direct normal stdout hashes and all 18 script SHA values match, recorded in `workspace-direct-output-comparison.json`. Full native receipt compressed in `workspace-replay.json.gz`, compact summary in `workspace-replay-summary.json`, actual logs `workspace-logs/`. Patched full source inventory `patched-archive-manifest.json.gz` has no upstream identity imputed by archive mode; baseline identity is separately verified.
- Exact registry links: 45 distinct claim IDs, all previously `proved` in stipulated scope. `target-claim-census.json` records exact source SHA and boundary text for each. The controls mix finite exact arithmetic, finite high-precision and floating controls. These executions do not complete analytic proofs, establish statistical asymptotics, or constitute Lean formalization. No mathematical counterexample or new scientific promotion found.

## Minimal explicit integration

Only three patch files, no broad discovery logic alteration and no existing mandatory gate weakened:
1. `computations/verification/verify_neumann_profile_rigidity_independent.py` — root-relative default described above.
2. `computations/maintenance/verify_workspace.py` — add exactly 18 independently reviewed bounded direct entrypoints to current existing reviewed root set; all existing explicit roots and missing-file fail-close guard retained.
3. `computations/maintenance/tests/test_reviewed_root_workspace_coverage.py` — expand exact expected subset to include those 18, maintain old coverage, add independent-cwd/default-explicit-invalid root test.

Focused unit tests: updated reviewed root 2/2 PASS, workspace sources 12/12 PASS, dependent replay 3/3 PASS. Ordinary CI will naturally discover selected controls through its existing workspace command; no full mandatory CI run in the isolated audit. Root discovery 1205→1223 (18 precisely new), 262→244 static unknown direct-route candidates, one of the latter is already known to have an explicit unittest route and should not count as unexecuted. Remaining 243 candidates must be classified rather than blindly added. Outside-root 385 unclassified direct-route paths unchanged. Exact route census reproduced using existing prior cycle7 `route_audit.py`; `route-census.json` and `patched-route-census.json` retain all known sets. No broad raw/dense runs, no sealed artifacts rewritten.

To reproduce direct isolated checks after applying patch to successor, `python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90` (and `--optimized` for separate outcomes). Workspace runner usage in full native receipt. Source inventory and exact command arguments recorded in package.

## Per-script execution

| Root script | Normal exit | Seconds | Optimized | Linked claims |
|---|---:|---:|---|---|
| `computations/verification/verify_circular_green_phase_stability.py` | 0 | 1.034 | explicit rejection | BGS-TRACE-1593, BGS-TRACE-1595, BGS-TRACE-1597, BGS-TRACE-1598 |
| `computations/verification/verify_neumann_profile_rigidity_independent.py` | 0 | 1.607 | explicit rejection | BGS-TRACE-1742, BGS-TRACE-1743, BGS-TRACE-1744, BGS-TRACE-1745 |
| `computations/verification/explicit_probe_odd_orbit_replay_20261211.py` | 0 | 6.132 | explicit rejection | BGS-TRACE-491, BGS-TRACE-492, BGS-TRACE-493 |
| `computations/verification/verify_neumann_adaptive_genus_independent.py` | 0 | 0.471 | explicit rejection | BGS-TRACE-1751, BGS-TRACE-1752, BGS-TRACE-1753 |
| `computations/verification/verify_neumann_arbitrary_word_winding.py` | 0 | 3.896 | explicit rejection | BGS-TRACE-1774, BGS-TRACE-1775, BGS-TRACE-1776 |
| `computations/verification/verify_neumann_haar_finite_34_41.py` | 0 | 0.717 | explicit rejection | BGS-TRACE-1710, BGS-TRACE-1711, BGS-TRACE-1712 |
| `computations/verification/verify_native_dark_escape_krylov.py` | 0 | 0.531 | explicit rejection | BGS-TRACE-1599, BGS-TRACE-1601, BGS-TRACE-1612 |
| `computations/verification/native_far_relative_area_exact.py` | 0 | 0.593 | same stdout SHA | BGS-TRACE-1047, BGS-TRACE-1051 |
| `computations/verification/native_forward_two_two_replay_20261211.py` | 0 | 0.392 | explicit rejection | BGS-TRACE-488, BGS-TRACE-489 |
| `computations/verification/native_offset_curvature_exact.py` | 0 | 0.046 | same stdout SHA | BGS-TRACE-1052, BGS-TRACE-1055 |
| `computations/verification/replay_native_physical_planck_graphs.py` | 0 | 0.050 | same stdout SHA | BGS-TRACE-717, BGS-TRACE-718 |
| `computations/verification/verify_neumann_critical_rankone.py` | 0 | 3.353 | explicit rejection | BGS-TRACE-1731, BGS-TRACE-1734 |
| `computations/verification/verify_neumann_even_stationary_charge.py` | 0 | 2.435 | explicit rejection | BGS-TRACE-1804, BGS-TRACE-1807 |
| `computations/verification/verify_neumann_native_harmonic_schur_repeated_independent.py` | 0 | 1.255 | explicit rejection | BGS-TRACE-1802, BGS-TRACE-1803 |
| `computations/verification/verify_neumann_native_joint_alternatives.py` | 0 | 0.822 | explicit rejection | BGS-TRACE-1793, BGS-TRACE-1794 |
| `computations/verification/verify_neumann_native_joint_alternatives_independent.py` | 0 | 0.734 | explicit rejection | BGS-TRACE-1793, BGS-TRACE-1794 |
| `computations/verification/replay_edge_prediction_cutoff.py` | 0 | 0.245 | same stdout SHA | BGS-TRACE-422, BGS-TRACE-423, BGS-TRACE-424 |
| `computations/verification/replay_native_physical_plateau_open_derivative.py` | 0 | 1.195 | same stdout SHA | BGS-TRACE-719, BGS-TRACE-720, BGS-TRACE-721 |

Full maintained-code assertion-entry policy static check passed, exit 0. No mathematical certification is inferred from this static policy result.

The full exact evidence bundle (source manifests, route census, the three patch files, actual focused runner receipt, normal and optimized runs and test logs) is `evidence.tar.gz`. Extract into a fresh directory, then run `sha256sum -c SHA256SUMS` there. The summary and target list beside the archive are reading copies.
