# Reproduction: full four-clock certificate at \(41^{33}\)

[Finite physical form factor](../../../mathematics/fixed-map/physical_native_41_n33_full_four_clock_form_factor.md) · [Common diagonal](../../../mathematics/fixed-map/physical_native_41_n33_common_diagonal_certificate.md) · [Wide-to-short comparison](../../../mathematics/fixed-map/physical_native_41_n33_wide_to_short_padic_certificate.md) · [Short transfer](../../../mathematics/fixed-map/physical_native_41_n33_short_transfer_certificate.md) · [Separate finite CUE tail](../../../mathematics/fixed-map/cue_plateau_fourth_cumulant_and_tail.md) · [Hash receipt](receipt.json) · [Generated norm bins](wide_to_short_J100_L2000.json).

This verifies a lower bound for the unmodified map at the single dimension \(N=41^{33}\), with zero character and fixed \(\tau=10^{-80}\). The methods are finite phase-residue bounds, exact rational estimates and independent proof checks. No script constructs the \(N\)-dimensional physical matrix, uses native trace samples, or tests the infinite-dimensional limit.

From the repository root, set `r=computations/verification` and run the physical certificate in this order:

```bash
set -euo pipefail
r=computations/verification
node "$r/replay_native_41_width_optimized_physical_stages_20261218.js"
node "$r/replay_native_wide_to_same_short_padic_norm_bins_20261218.js" 100 2000 \
  | python3 "$r/replay_native_41_n33_wide_to_short_J100_certificate_20261218.py"
node "$r/replay_native_joint_common_diagonal_regular_Gram_and_cross_20261218.js"
node "$r/replay_native_joint_common_diagonal_regular_derivative_20261218.js"
node "$r/replay_native_joint_common_diagonal_inherited_long_norms_20261218.js"
node "$r/replay_bgs_native_regular_primitive_E_Qdom0_cross_20261218.js"
node "$r/replay_bgs_native_three_frequency_Born_onsite_J200_20261218.js"
node "$r/replay_native_41_n33_common_diagonal_cosine_tangent_20261218.js"
node "$r/replay_native_41_n33_residual_singular_dominant_cross_20261218.js"
node "$r/replay_native_J100_mixed_Born_p2_offsite_interaction_20261218.js"
node "$r/replay_native_active_Born_Hessian_J200_improvement_20261218.js"
node "$r/replay_native_four_clock_J200_weighted_onsite_rank_refinement_20261218.js"
node "$r/replay_native_full_common_Born_weighted_mixed_fibers_20261218.js"
node "$r/replay_native_41_n33_common_diagonal_floors_only_20261218.js"
node "$r/replay_native_J100_inherited_common_Born_signed_tail_20261218.js"
node "$r/replay_bgs_native_linear_two_gauge_Y_norm_mod_p2_bins_20261218.js"
node "$r/replay_native_J100_whole_Q_source_homological_cost_20261218.js"
for job in reg cubic regAKK causticAKK; do
  python3 "$r/replay_native_41_n33_caustic_cubic_real_test_budget_20261218.py" 100 all any "$job"
done
python3 "$r/replay_native_J100_Woff_linear_regular_grade5_20261218.py" 100 all
node "$r/replay_native_J100_Woff_untrimmed_one_caustic_20261218.js"
node "$r/replay_native_J100_Woff_untrimmed_multi_caustic_20261218.js"
python3 "$r/replay_native_J100_full_four_clock_sign_from_audited_caps_20261218.py"
node "$r/replay_native_n33_full_four_clock_independent.cjs"
```

The fast last two checks verify only the integration and final arithmetic from the certified caps, not the preceding operator bounds. The four-clock fraction is exactly `3668326628445241703/1278400500000000000`. The independent CUE comparison can be checked separately with `python3 computations/verification/replay_native_n33_cue_plateau_tail.py`. It bounds a finite Haar tail rather than estimating it by repeated simulation.

Use a Node release with BigInt support, Python 3.8 or later, and NumPy for the regular grade-five step. Three raw phase-output steps contain directed floating arithmetic with the bounds given in the physical proof; the last cap and form-factor checks are exact rational. Raw stdout displays include time or floating summaries and need not be bit-identical across implementations. The verified caps and the exact theorem fraction are the comparisons to reproduce.
