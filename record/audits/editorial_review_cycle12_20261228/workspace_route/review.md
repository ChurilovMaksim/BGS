# Cycle 12: finite verifier execution coverage and independent TRACE675 interval strengthening

Exact baseline local `9572d6c8449dc9badd0605bc8e80108fc8098eb3`, Git tree `24e6bcddd8dca540123ba2c643ccdfa107887c4e`, corresponding published commit `c824ef7dfdac2c64c2dc613ef1b6af7bd428e396` (integration lead). Independently compare exact Git archive to isolated scratch: 28,612 files, no changed/missing/extra before patch. All 171 prior unclassified root source SHA-256s unchanged. No shared checkout modifications and no full/dense raw run.

20 reviewed bounded linked roots, no prior actual executable filename references. Direct normal 20/20 PASS (18.149s wall), optimized 20/20 expected (18.389s wall: 17 exact same stdout SHA PASS and 3 explicit refusal of assertion-disabled Python). Existing production workspace route 20/20 PASS in 60.270s, exact source tree unchanged (`2e95f83eba8e48c5281197b6efba3ad49bc1e65c7766aa1f6b1cbfe3e5eea7ca` before and after), all source and log hashes equal direct run. Explicit coverage and named artifact gate maintained; tests reviewed roots 2/2, output artifacts 4/4, source manifests 12/12, dependent replay 3/3. No full suite/Lean certification. 16 existing proved registry claims (exact bindings in `target-claim-census.json`, `target-source-digests.json`), no promotion. Controls are finite exact integer/rational arithmetic and Weyl/CRT screens, finite high-precision interval strict signs, and supplementary floating diagnostic portions explicitly identified by original scripts. No universal original-map asymptotic conclusion.

## Independent numerical certificate redecision beyond routine replay

`independent_cotangent_rational.py`: pure Python integers and Fraction, no mpmath or repository import. Independently reconstruct exact 32 Gaussian-integer Weyl symbol coefficients (scaled by 4000); separate exact comparison matches all 32 maintained coefficients (`independent-symbol-match.json`, primary source hashes included). Independently compute split classes and the log coefficient 100 mod 343. Retain the author combinatorial conditional count formula as a mathematical input, not claim a new proof of that formula. Re-evaluate all 2,456 nonzero count terms using fixed-point interval endpoints in integer scale 10^32; each operation directed floor/ceil, interval square root by integer `isqrt`; exact alternating rational Machin identity brackets for pi; sine/cosine Taylor 28 terms with rigorous Lagrange derivative bound 1 and x in [0,4] (including remainder interval). All 16 strict brackets (8 unit + 8 full conditional finite-alphabet intervals) independently PASS, 0.56s, no floating or interval-library dependence. Normal and `-O` byte-identical. Exact rational endpoints and depth contributions in `independent-cotangent.json`, output in optimized file matches. Approximate outward bounds displayed below only for orientation, exact endpoints govern decisions, both colors identical to shown digits.

| c | Unit interval (approx endpoints) | Full finite interval (approx endpoints) |
|---:|---:|---:|
|25|[-.031882490935,-.031526274383]|[-.034597377107,-.034145744658]|
|32|[.607005870436,.607363025912]|[.604290984265,.604743555637]|
|39|[-.035722728377,-.035355588288]|[-.038437614549,-.037975058563]|
|46|[-.177136891397,-.176737927312]|[-.179851777569,-.179357397587]|

Adversarial falsification: actual author unit interval c32 positive expected bracket replaced by impossible negative, and independently implemented full interval similarly replaced; both reject normal and -O (4/4 negative controls). No change to author scripts or sealed evidence. Confirms the supplied finite count formula's strict sign brackets without relying on mpmath interval arithmetic; does not certify the o(1) tails or promote general asymptotic theorem. Protected second-order j99 author interval replay additionally freshly passes (6.919s direct normal), separately scoped numerical certificate; independent fixed-point script does not re-evaluate its FFT/Gershgorin matrix.

## Minimal registry-linked execution correction

`patch/` two ready files: add 20 explicit reviewed standalone root entries and require these names to remain discoverable and linked. Checker SHA baseline `950369432c1ddf29888cc94e77b9fba882dcfb47e13631902feb85f6642916ea`, result `b35e7e22c6cc6cbb07fc611eed1f240104d498b5d82f24908c139f74171cd1fa`. Coverage test baseline `d0014165d6263879f4a3066ed126955118db174f4ada8259a082b47e337bcefa`, result `789e7eba95c380018dabc08ba647e6a74f6cd737814f2add5daec95ce5dec14b`. Exact patched archive source delta only these two files, no additions. Direct discovery 1283→1303. Remaining unclassified 171→151, previous four dark module transitive coverage retained; do not assume remaining scripts broken or safely runnable. No mandatory timeout, test or source/artifact guard changed. No actual new fail-open or critical mathematical counterexample discovered in checked scope.

Reproduce an exact public baseline non-Git archive plus `reviewed-roots.patch`: `python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90` and repeat `--optimized`; `python independent_cotangent_rational.py` (and `-O`). Generate local manifest with `python computations/maintenance/workspace_sources.py --output /path/to/manifest.json`; invoke `python computations/maintenance/verify_workspace.py --archive-manifest /path/to/manifest.json --build /path/to/build --logs /path/to/logs --output /path/to/receipt.json --workers 2 $(sed 's/^/--only /' selection.txt)` from archive. Full compressed native receipt and source manifest provided (`workspace-replay.json.gz`, `patched-archive-manifest.json.gz`, manifest digest `c570fddb2d1fb900a4d93c8000fd8196010dd702dd80b1cc1bf4d4c6bc9a1e95`).

## Actual selected controls

| Root | Seconds | Optimized outcome | Claim IDs |
|---|---:|---|---|
| `balanced_rounding_fixture_20261027.py` | 0.177 | explicit rejection | BGS-TRACE-114 |
| `certify_7power_full_cotangent_signs.py` | 0.754 | PASS same stdout | BGS-TRACE-675 |
| `certify_7power_protected_second_order.py` | 6.919 | PASS same stdout | BGS-TRACE-674 |
| `certify_7power_unit_cotangent_signs.py` | 0.667 | PASS same stdout | BGS-TRACE-675 |
| `explicit_probe_log_field_replay_20261211.py` | 0.140 | explicit rejection | BGS-TRACE-494 |
| `forward_position_distortion_replay_20261211.py` | 0.132 | explicit rejection | BGS-TRACE-481 |
| `replay_7power_fixed_tau_grid_scales.py` | 0.246 | PASS same stdout | BGS-TRACE-674 |
| `replay_7power_full_twirl_kernel.py` | 0.125 | PASS same stdout | BGS-TRACE-674 |
| `replay_7power_ordered_average_gap.py` | 0.047 | PASS same stdout | BGS-TRACE-677 |
| `replay_7power_protected_fold_density.py` | 0.869 | PASS same stdout | BGS-TRACE-676 |
| `replay_7power_protected_fold_grid.py` | 0.719 | PASS same stdout | BGS-TRACE-676 |
| `replay_composite_maximal_runs.py` | 0.337 | PASS same stdout | BGS-TRACE-463 |
| `replay_mixed_clock_ward.py` | 0.630 | PASS same stdout | BGS-TRACE-490 |
| `replay_native_physical_literal_shell_calibration.py` | 0.064 | PASS same stdout | BGS-TRACE-724 |
| `replay_native_physical_plateau_far_transfer.py` | 0.124 | PASS same stdout | BGS-TRACE-716 |
| `replay_native_physical_shallow_shell.py` | 3.752 | PASS same stdout | BGS-TRACE-723 |
| `replay_native_physical_split_line_quadrature_signed.py` | 0.076 | PASS same stdout | BGS-TRACE-687 |
| `replay_native_physical_two_windows.py` | 0.493 | PASS same stdout | BGS-TRACE-715 |
| `replay_native_planck_deck_window_geometry.py` | 1.474 | PASS same stdout | BGS-TRACE-740 |
| `replay_native_rank3_terminal_ttstar_exact.py` | 0.269 | PASS same stdout | BGS-TRACE-738 |
