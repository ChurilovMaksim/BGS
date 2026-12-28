# Cycle 14 bounded root coverage

Exact local baseline `410bfb772edc758a1e7651ee3fb3d9e64cdbc14d`, public `f4327987d24eb72647a5802abf0e4aeb4d598125`, tree `7f8c29560d7d1513217572726c80ca0e87583009`. Exact Git archive independently compared 28,755 files with zero changes/missing/extra. All 131 source candidates unchanged from previous hash census. Twenty further explicitly bounded directly linked roots selected; prior executable reference map empty for all 20.

Normal 20/20 PASS (sum child elapsed 65.743s); optimized 20/20 expected (sum child elapsed 54.985s), **6 explicit assertion-disabled rejections and 14 byte-identical stdout**. Actual production focused workspace 20/20 PASS (67.787s wall) with complete source tree unchanged SHA `f3d6e13397c31e3d5e11ac0c609ce7542864173ef1f244a6a51da4d182e69679`. Eighteen exact same stdout, one exact combined stderr+stdout (the existing NumPy trapz deprecation warning), one original_channel_gap JSON exact except the explicitly named elapsed_seconds field. Raw logs and precise equivalence evidence retained; no numerical-output suppression. Four focused regression suites 2+4+12+3 PASS. No genuine new failure or downstream-proof gap found; no scientific status promotion. Nineteen existing proved claim links, including conditional-in-scope results, not nineteen freshly proved theorems.

Two-file patch only; no existing mandatory check or artifact gate weakened. Checker `137b2058f56c04382c7b2faed7f3efed334644f03c0f807aef85c4421083d6ff` → `da4989747366728500e475c953867286c32dc75542cadd3e9907ab5bc59c8c98`; test `fbffaaf6a63d68de79b36269ee832346272854e7c8fecb30b22372ed5ba1dea1` → `1fea4972fbb28dc512bee281f51c7eba896b7eb1aad9d3b1266aa157e0b76bf0`. Discovery 1323→1343 (actual patched discovery confirmed); unclassified131→111. Source hashes and exact remaining list accompany package. No full CI/Lean/dense run.

Reproduce exact non-Git source archive plus reviewed-roots.patch: `python replay_targets.py --root /path/to/source --targets targets.json --output normal.jsonl --timeout 90` then repeat with --optimized. In source root generate manifest `python computations/maintenance/workspace_sources.py --output /path/to/manifest.json`, then `python computations/maintenance/verify_workspace.py --archive-manifest /path/to/manifest.json --build /path/to/build --logs /path/to/logs --output /path/to/receipt.json --workers 2 $(sed 's/^/--only /' /path/to/selection.txt)`. Manifest SHA `e92e091a4e923582dee2fa26097aea20e6f10f42cbbbd8e738fe4558a40f6f54`. Actual receipt and manifest included gzip; finalize.py is local receipt-assembly script, not needed to replay.

Separate scientific recertification packages: TRACE676 protected finite saddle phase gap/phase-grid arithmetic via symmetric midpoint series; TRACE814 specified literal physical pair positive onsite/negative switching sign independently recertified. Both retain exact native source scope.

| Root | Normal seconds | Optimized result | Claim IDs |
|---|---:|---|---|
| `original_channel_gap.py` | 1.461 | explicit refusal | BGS-FM-020 |
| `replay_7power_protected_fold_saddles.py` | 25.781 | PASS exact stdout | BGS-TRACE-676 |
| `replay_native_41_coarsened_prefix_regular_pencil.py` | 0.347 | PASS exact stdout | BGS-TRACE-818 |
| `replay_native_41_flat_full_residue_hadamard.py` | 1.031 | PASS exact stdout | BGS-TRACE-820 |
| `replay_native_41_full_prefix_rank_two_secular.py` | 4.540 | PASS exact stdout | BGS-TRACE-817 |
| `replay_native_41_refined_dark_sector_census.py` | 0.542 | PASS exact stdout | BGS-TRACE-821 |
| `replay_native_41_three_energy_six_isolated_prefix_classes.py` | 1.137 | PASS exact stdout | BGS-TRACE-816 |
| `replay_native_full_position_frame.py` | 3.231 | PASS exact stdout | BGS-TRACE-750 |
| `replay_native_gibbs_stopping_control.py` | 8.453 | explicit refusal | BGS-TRACE-593 |
| `replay_native_rank3_balanced_weyl_defect_exact.py` | 2.044 | PASS exact stdout | BGS-TRACE-739 |
| `replay_native_prime_phase_rigidity.py` | 1.797 | PASS exact stdout | BGS-TRACE-456 |
| `replay_native_physical_plateau_far_sign.py` | 6.868 | PASS exact stdout | BGS-TRACE-713 |
| `replay_native_physical_plateau_unsigned_barrier.py` | 2.035 | PASS exact stdout | BGS-TRACE-683 |
| `replay_native_plateau_inverse_packets.py` | 1.542 | PASS exact stdout | BGS-TRACE-725 |
| `replay_native_common_dipole_ward.py` | 0.675 | PASS exact stdout | BGS-TRACE-470 |
| `replay_split_collision_small.py` | 0.122 | PASS exact stdout | BGS-TRACE-806 |
| `verify_neumann_adjacent_genus.py` | 0.679 | explicit refusal | BGS-TRACE-1752 |
| `verify_neumann_elementary_abelian_deck_circuit.py` | 0.608 | explicit refusal | BGS-TRACE-1781 |
| `verify_neumann_fixed_laplace_rate_obstruction.py` | 2.369 | explicit refusal | BGS-TRACE-1786 |
| `verify_neumann_fixed_laplace_smooth_independent.py` | 0.481 | explicit refusal | BGS-TRACE-1786 |
