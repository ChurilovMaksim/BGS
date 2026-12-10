import Mathlib.Tactic

/-! Arithmetic kernel for the literal fixed-coupling two-period witness. -/

namespace Bgs.EdgePressurePeriodicGuard

theorem normalized_periodic_determinant_floor
    (a u v w t : ℝ) (ha : 100 < a) (hu : 18 < u)
    (ht : 0 ≤ t) (ht' : t ≤ 1 / 10000)
    (hv : |v| ≤ 41 ^ 3 / 6 * t ^ 2) (hw : |w| ≤ 41 ^ 2 / 2) :
    1799 < a * u + v * w := by
  have ht2 : t ^ 2 ≤ (1 / 10000 : ℝ) ^ 2 := by nlinarith
  have hv' : |v| ≤ (41 ^ 3 / 6 : ℝ) * (1 / 10000 : ℝ) ^ 2 := by nlinarith
  have hb : |v * w| ≤ ((41 ^ 3 / 6 : ℝ) * (1 / 10000 : ℝ) ^ 2) * (41 ^ 2 / 2) := by
    rw [abs_mul]
    exact mul_le_mul hv' hw (abs_nonneg _) (by norm_num)
  have hc : -1 ≤ v * w :=
    (abs_le.mp (hb.trans (by norm_num : ((41 ^ 3 / 6 : ℝ) *
      (1 / 10000 : ℝ) ^ 2) * (41 ^ 2 / 2) ≤ 1))).1
  have hpos : (0 : ℝ) < u := by linarith
  have hl := mul_lt_mul_of_pos_right ha hpos
  linarith

#print axioms normalized_periodic_determinant_floor

end Bgs.EdgePressurePeriodicGuard
