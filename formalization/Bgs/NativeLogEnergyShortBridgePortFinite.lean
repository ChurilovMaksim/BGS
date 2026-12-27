import Mathlib
/-! Narrow finite guards only, not the native analytic argument. -/
namespace Bgs.NativeLogEnergyShortBridgePortFinite
theorem radial_chord_square (r c : ℝ) :
    1+r^2-2*r*c = (1-r)^2+r*(2-2*c) := by ring
theorem radial_chord_lower (r c : ℝ) :
    r*(2-2*c) ≤ 1+r^2-2*r*c := by nlinarith [sq_nonneg (1-r)]
theorem finite_native_deficit_certificate :
    (68097454289/6000000000 : ℚ)-6/5-2/(5*41^33) > 101/10 := by norm_num
theorem high_projection_floor (n : ℝ) (hn : 3 ≤ n) :
    0 < 1-2/n := by
  have hp : 0 < n := by linarith
  apply sub_pos.mpr
  rw [div_lt_iff₀ hp]
  linarith
theorem weighted_bad_mass (a b t : ℝ) (ht : 0 < t) (h : t*a ≤ b) :
    a ≤ b/t := (le_div_iff₀ ht).2 (by simpa [mul_comm] using h)
#print axioms radial_chord_square
#print axioms radial_chord_lower
#print axioms finite_native_deficit_certificate
#print axioms high_projection_floor
#print axioms weighted_bad_mass
end Bgs.NativeLogEnergyShortBridgePortFinite
