# Cycle 19 bounded root coverage

Exact local baseline 6e2d836c5cf67f7934befafa490c8b3d2c336c2d, tree 7613643a86aacc130f89494f7f615e0a2261a3ff. Complete independent Git archive comparison: 29,142 exact files; no changes/missing/extra. All 31 prior unclassified source hashes unchanged. From those 31, select 20 bounded, directly linked, previously undiscovered roots (prior executable-reference map empty). Remaining 11 not forced into mandatory coverage because of combinatorial/dense/argument-heavy fixtures; classify separately, not assumed failing.

Normal direct 20/20 PASS (sum child elapsed 65.392s), optimized 20/20 expected (25.103s), 15 explicit assertion-disabled refusals and five byte-identical PASS output. Four bounded direct lanes each BLAS one thread, prior exact cycle18 source files verified unchanged in new committed archive. Focused production workspace archive run 20/20 PASS (39.534s), all raw stdout byte-identical and source unchanged SHA b5bb7b368ad1794d166676fda8cd0e87db0136bb2f6eb76b85c8266d900dd623. Exact progress checksum e36f78b5d2f393733451f9ec7b30a2ebb7c49b9d34e61f187f969356d1963a5f, all 20 indexed completion rows match final JSON, checks/source true plus process exit0. Five focused test suites 2+4+12+3+4 PASS. Nineteen existing proved claims linked; no new mathematical claim nor identified downstream proof-breaking defect. No full CI/Lean, no heavy producer and no proof promotion.

Exactly two-file patch: checker cf2950afba5f610ec5496bde82709944df9f16dfc8e5218a7b8f23c7c9e0a8f7 → 3ef382905e0cc2cf6471f9fc9761113cc1683f72f43b6c3f076ad09209da94a6; coverage test d048fd6a994d5ff8eb7668986dd6d780d9704d456abbd1a27d7003424adfd99c → ad8c95b611c28472559466264dcba96b57302b896896d1c10565ee09e43324d3. Actual discovery1423→1443, unclassified31→11. No mandatory checks or dispatcher/timeout/source gates weakened.

Reproduce: exact non-Git archive plus reviewed-roots.patch; python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 55 then repeat with --optimized. Generate archive manifest with python computations/maintenance/workspace_sources.py --output /path/to/manifest.json; run python computations/maintenance/verify_workspace.py --archive-manifest /path/to/manifest.json --build /path/to/build --logs /path/to/logs --output /path/to/receipt.json --workers 2 $(sed 's/^/--only /' /path/to/selection.txt). Captured full manifest+receipt compressed, final progress raw JSONL retained. finalize.py local evidence assembly, not required for replay.

Independent science separately scoped: TRACE471 direct cyclic matrix Smith for 8,000 dimensions/clocks plus 2,325 exact source character transforms, and TRACE454 actual literal N=3 m3,4 directed Arb full three-axis DFT and conditional averages (1,072 coefficients, 16 masks). Exact source and relevant claim records unchanged against new committed baseline as cross-bindings show; no asymptotic scope promotion.

| Root | Normal seconds | Optimized result | Claim IDs |
|---|---:|---|---|
| replay_general_cat_exact_bins.py | 4.131 | PASS exact stdout | BGS-TRACE-476 |
| replay_native_anchored_short_overlap_physical.py | 18.272 | PASS exact stdout | BGS-TRACE-736 |
| replay_native_block_ward_pell_fibers.py | 1.858 | PASS exact stdout | BGS-TRACE-471 |
| replay_native_high_charge_power.py | 3.372 | PASS exact stdout | BGS-TRACE-454 |
| replay_uniform_marker_high_contact_power_tail.py | 3.152 | PASS exact stdout | BGS-TRACE-824 |
| verify_native_superlinear_mesoscopic_sieve.py | 0.510 | explicit refusal | BGS-TRACE-1854 |
| verify_neumann_growing_genus.py | 1.052 | explicit refusal | BGS-TRACE-1730 |
| verify_neumann_heisenberg_relative_trace.py | 2.650 | explicit refusal | BGS-TRACE-1788 |
| verify_neumann_native_gibbs_homoclinic_conditional_frostman.py | 4.979 | explicit refusal | BGS-TRACE-1819 |
| verify_neumann_native_harmonic_joint_matrix_entry_cdf.py | 0.362 | explicit refusal | BGS-TRACE-1805 |
| verify_neumann_native_harmonic_relative_cdf.py | 3.087 | explicit refusal | BGS-TRACE-1791 |
| verify_neumann_native_harmonic_schur_all_permutation.py | 3.834 | explicit refusal | BGS-TRACE-1802 |
| verify_neumann_native_logarithmic_nonpair_gaussian_independent.py | 0.250 | explicit refusal | BGS-TRACE-1817 |
| verify_neumann_native_unbalanced_harmonic_chosen_gauge.py | 1.968 | explicit refusal | BGS-TRACE-1808 |
| verify_neumann_nearby_surgery.py | 1.456 | explicit refusal | BGS-TRACE-1761 |
| verify_neumann_sharp_haar_threshold.py | 0.322 | explicit refusal | BGS-TRACE-1722 |
| verify_neumann_signed_gap_poisson_localization.py | 3.664 | explicit refusal | BGS-TRACE-1785 |
| verify_neumann_triangular_haar.py | 3.187 | explicit refusal | BGS-TRACE-1721 |
| verify_neumann_unshadowed_odd_winding.py | 2.413 | explicit refusal | BGS-TRACE-1775 |
| verify_neumann_weighted_relative_gap_phase.py | 4.873 | explicit refusal | BGS-TRACE-1785 |
