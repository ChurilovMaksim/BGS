# Cycle 15 bounded root coverage

Exact local baseline 8e2c7f8ef1e021b3dfdb912319690ffcb94857c8, public e256e90a7e7f51636e4241f674b94662fb00de6b, tree d45426055b8d6d7c1283a7c2cb579efda2540fb5. Independently compared complete Git archive: 28,838 files exactly, no changes/missing/extra. All 111 prior unclassified source hashes unchanged. Explicit review and direct linking established 20 further bounded roots, all prior executable reference maps empty.

Direct normal 20/20 PASS (sum child elapsed 31.765s); optimized 20/20 expected (34.498s), 3 explicit assertion-disabled refusals and 17 byte-identical stdout. Production focused archive route 20/20 PASS (51.591s), all 20 raw stdout byte-identical with direct normal run, source tree unchanged SHA d143185c9c56489f009cf0db7af2a55447349cd7e5604f02e748e6791998a623. Four focused test suites 2+4+12+3 PASS. Eighteen existing proved claim links, not eighteen freshly proved theorems. No new failure or downstream-proof gap identified for this scoped route batch. No full CI, Lean, heavy raw generation or proof promotion.

Patch exactly two files, no mandatory check/output gate weakening: checker SHA da4989747366728500e475c953867286c32dc75542cadd3e9907ab5bc59c8c98 → da177e29f4db4bea4c0293223c7576540025e2e2368711150eea236ce731f714; coverage test SHA 1fea4972fbb28dc512bee281f51c7eba896b7eb1aad9d3b1266aa157e0b76bf0 → b9377772a02985366817f57023b3efb9c145b2668274d80a8d01bce51a182230. Discovery1343→1363 (actual patched discovery confirmed), unclassified111→91. Exact remaining list and source bindings included.

Reproduce exact non-Git source archive plus reviewed-roots.patch: python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90 then repeat with --optimized. In source root generate manifest: python computations/maintenance/workspace_sources.py --output /path/to/manifest.json and invoke python computations/maintenance/verify_workspace.py --archive-manifest /path/to/manifest.json --build /path/to/build --logs /path/to/logs --output /path/to/receipt.json --workers 2 $(sed 's/^/--only /' /path/to/selection.txt). Actual manifest SHA 513bd147655d182c0d3e904f49ec83032ee07d458dc6eb18a39a5cb3af2660fb; native full manifest and receipt included compressed. finalize.py is local evidence assembly code, not required to replay.

Independent scientific packages separately available: TRACE544 literal inverse N=3 rational contraction; TRACE814 finite actual N=41² full primitive block exact cyclotomic isolated port and all mod-41 incidence census; TRACE809 independent rational pairable+chronological budgets and four signed Laguerre intervals. All retain finite/analytic scope; no asymptotic BGS promotion.

| Root | Normal seconds | Optimized result | Claim IDs |
|---|---:|---|---|
| replay_native_41_all_order_two_energy_switching.py | 0.747 | PASS exact stdout | BGS-TRACE-814 |
| replay_native_41_multiport_two_rail_prefix.py | 0.107 | PASS exact stdout | BGS-TRACE-819 |
| replay_native_41_n33_T22_pairable_reduction.py | 0.555 | PASS exact stdout | BGS-TRACE-809 |
| replay_native_41_n33_two_energy_onsite_sign.py | 1.189 | PASS exact stdout | BGS-TRACE-814 |
| replay_native_inverse_literal_three.py | 0.222 | explicit refusal | BGS-TRACE-544 |
| replay_native_deck_rare_packet_guard.py | 0.644 | PASS exact stdout | BGS-TRACE-740 |
| replay_native_open_weyl_cone.py | 0.630 | PASS exact stdout | BGS-TRACE-752 |
| replay_native_physical_plateau_comoving_blocks.py | 0.586 | PASS exact stdout | BGS-TRACE-722 |
| replay_native_physical_plateau_open_matched.py | 1.413 | PASS exact stdout | BGS-TRACE-721 |
| replay_native_physical_plateau_signed_transport.py | 0.067 | PASS exact stdout | BGS-TRACE-712 |
| replay_native_relative_plateau_excess.py | 1.717 | PASS exact stdout | BGS-TRACE-673 |
| replay_native_reverse_crossover_matrix.py | 1.208 | PASS exact stdout | BGS-TRACE-448 |
| replay_native_split_orbit_meanvalue_coefficients.py | 0.594 | PASS exact stdout | BGS-TRACE-678 |
| replay_native_split_orbit_rational_carriers.py | 0.136 | PASS exact stdout | BGS-TRACE-678 |
| replay_native_uncentered_deck_aperture_exact.py | 15.898 | PASS exact stdout | BGS-TRACE-741 |
| replay_native_weak_kick_signed_gauss.py | 0.486 | PASS exact stdout | BGS-TRACE-449 |
| replay_rare_scalar_cartan.py | 0.040 | PASS exact stdout | BGS-TRACE-806 |
| verify_affine_squeezed_packets.py | 4.192 | PASS exact stdout | BGS-TRACE-788 |
| verify_native_arithmetic_conditioning.py | 1.087 | explicit refusal | BGS-TRACE-1860 |
| verify_neumann_dyadic_sublattice_intersection.py | 0.247 | explicit refusal | BGS-TRACE-1809 |
