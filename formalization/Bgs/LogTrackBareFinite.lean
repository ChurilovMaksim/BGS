import Mathlib

/-!
Finite algebra guards for logarithmic row losses and the bare subgroup
character bound. No geometric or spectral asymptotic is formalized.
Uncompiled draft.
-/

namespace Bgs

theorem row_local_density_margin :
    (47/200 : ℚ) + 49/100 = 145/200 ∧
    47/100 + (49/200 : ℚ) = 143/200 := by norm_num

theorem row_local_volume_margin :
    (47/100 : ℚ) + 49/100 + 143/200 = 335/200 := by norm_num

theorem row_local_tiny_gain :
    (52/100 : ℚ) + 49/100 = 101/100 := by norm_num

theorem row_local_large_gain :
    (47/100 : ℚ) + 48/100 + 71/100 = 166/100 := by norm_num

theorem row_local_two_large_center_margin :
    (1 : ℚ) - 2*(66/100) = -(32/100) := by norm_num

theorem row_local_large_cycle_center_margin (q : ℝ)
    (hq : 402 ≤ q) :
    1 - (q-1)/200 ≤ -q/400 := by linarith

theorem bare_scalar_count (p q : ℝ) (hp : 1 ≤ p)
    (hq : 1 ≤ q) :
    (1 + (1-1/q)/p)/q ≤ 2/q := by
  have hp0 : 0 < p := by linarith
  have hq0 : 0 < q := by linarith
  have h : (1-1/q)/p ≤ 1 := by
    apply (div_le_iff₀ hp0).2
    have := one_div_nonneg.mpr (le_of_lt hq0)
    nlinarith
  exact (div_le_div_iff_of_pos_right hq0).2 (by linarith)

theorem galois_cubic_variance_numerator :
    (2 : ℤ)*(9^2+3^2+81^2+3^2) = 13320 := by norm_num

theorem galois_cubic_positive_fraction :
    (13320-80^2 : ℚ)/(384^2-80^2) > 49/1000 := by norm_num

#print axioms galois_cubic_variance_numerator
#print axioms galois_cubic_positive_fraction

#print axioms row_local_density_margin
#print axioms row_local_volume_margin
#print axioms row_local_tiny_gain
#print axioms row_local_large_gain
#print axioms row_local_two_large_center_margin
#print axioms row_local_large_cycle_center_margin
#print axioms bare_scalar_count

end Bgs
