# Cycle 16 bounded root coverage

Exact local baseline 4c0352d3b10bb36a9dfb7c0c12e2f37e094b490e, public aa62cce4a115f7f43b94f868591af91ce1002a58, tree 8ece536ef92157354e0013618517be242e45ec3f. Independently compared complete Git archive: 28,907 exact files, no changes/missing/extra. All 91 prior unclassified source hashes unchanged. Explicit review and direct linking identified 20 further bounded roots, all prior executable reference maps empty.

Direct normal 20/20 PASS (sum child elapsed 68.693s); optimized 20/20 expected (10.441s), 13 explicit assertion-disabled refusals and 7 byte-identical stdout. Production focused archive route 20/20 PASS (53.411s), all 20 raw stdout byte-identical with direct normal; source unchanged SHA abc1907b078d52f43332ede4e5fef83aae4edc05ef9da244ab8614116ac85099. Four focused test suites 2+4+12+3 PASS. Seventeen existing proved claim links, not seventeen freshly proved theorems. No genuine downstream-proof gap found in this scoped batch; no full CI, Lean, heavy raw generation or proof promotion.

Patch exactly two files, no mandatory check/output gate weakening: checker SHA da177e29f4db4bea4c0293223c7576540025e2e2368711150eea236ce731f714 → 0c6a5bd313a4d9152924cf358937f165c80b2ce1c526f721cd2cc79eba2448f1; coverage test SHA b9377772a02985366817f57023b3efb9c145b2668274d80a8d01bce51a182230 → 00f989130f84fc6f8de81007c57ae0086deafa9c030cb4b9e8943883f9b47e60. Discovery 1363→1383, unclassified91→71. Actual patched discovery confirmed. Exact remaining list and source bindings included.

Reproduce exact non-Git source archive plus reviewed-roots.patch: python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90 then repeat with --optimized. In source root generate manifest: python computations/maintenance/workspace_sources.py --output /path/to/manifest.json and invoke python computations/maintenance/verify_workspace.py --archive-manifest /path/to/manifest.json --build /path/to/build --logs /path/to/logs --output /path/to/receipt.json --workers 2 $(sed 's/^/--only /' /path/to/selection.txt). Actual manifest SHA 30900355d0eb3b69003c839d75ec05f76d77fc87b4d82545f7a2e34b75fa5f85; full native manifest and receipt included compressed. finalize.py local evidence assembly, not required to replay.

Independent scientific packages separate: TRACE672 exact arithmetic all 53 finite plateau dimensions; TRACE457 all 43 native sample row-transversal determinants exact algebraic nonzero via finite field; TRACE807 independently recertified finite actual 41-adic Cayley lower bounds; TRACE1732 exact finite conductor-one optimizer and rate. No fixed-strength asymptotic promotion. Separate combined final root watchdog/progress patch replay package validates actual new routes and named producer, all three focused PASS, source/artifact/watchdog controls and indexed completion receipts checked.

| Root | Normal seconds | Optimized result | Claim IDs |
|---|---:|---|---|
| replay_bounded_offset_words.py | 2.030 | PASS exact stdout | BGS-TRACE-478 |
| replay_cayley_spectral_barriers.py | 0.104 | PASS exact stdout | BGS-TRACE-807 |
| replay_literal_shadow_alias.py | 0.551 | explicit refusal | BGS-TRACE-485 |
| replay_native_41_three_energy_exact_prefix_SU3.py | 5.636 | PASS exact stdout | BGS-TRACE-816 |
| replay_native_7power_primitive_twirl.py | 0.145 | PASS exact stdout | BGS-TRACE-674 |
| replay_native_diagonal_trace_injectivity.py | 2.865 | PASS exact stdout | BGS-TRACE-457 |
| replay_native_plateau_deficit_7power.py | 0.614 | PASS exact stdout | BGS-TRACE-672 |
| replay_native_shadow_alias_partition.py | 0.580 | PASS exact stdout | BGS-TRACE-485 |
| verify_neumann_arbitrary_calendar_tubes.py | 16.120 | explicit refusal | BGS-TRACE-1774 |
| verify_neumann_arbitrary_mask_twist_gauge.py | 7.007 | explicit refusal | BGS-TRACE-1763 |
| verify_neumann_arbitrary_mask_twist_gauge_independent.py | 14.799 | explicit refusal | BGS-TRACE-1763 |
| verify_neumann_circular_gibbs_transport.py | 1.487 | explicit refusal | BGS-TRACE-1773 |
| verify_neumann_conditional_pin_transfer.py | 0.879 | explicit refusal | BGS-TRACE-1761 |
| verify_neumann_critical_two_copy.py | 8.650 | explicit refusal | BGS-TRACE-1732 |
| verify_neumann_elementary_abelian_metric.py | 0.383 | explicit refusal | BGS-TRACE-1781 |
| verify_neumann_growing_degree_gap.py | 0.246 | explicit refusal | BGS-TRACE-1750 |
| verify_neumann_growing_degree_gap_independent.py | 0.288 | explicit refusal | BGS-TRACE-1750 |
| verify_neumann_heisenberg_collective_commutator_independent.py | 0.518 | explicit refusal | BGS-TRACE-1782 |
| verify_neumann_laguerre_gauss_radau_sharpness.py | 3.148 | explicit refusal | BGS-TRACE-1790 |
| verify_neumann_native_quantitative_schmidt_delocalization.py | 2.643 | explicit refusal | BGS-TRACE-1814 |
