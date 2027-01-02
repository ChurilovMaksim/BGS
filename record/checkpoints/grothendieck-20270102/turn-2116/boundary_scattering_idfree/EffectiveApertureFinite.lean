import Mathlib
namespace EffectiveApertureFinite

theorem quotient_bounds (g : ℝ) (h0 : 0 ≤ g) (h1 : g ≤ 1) :
    g/2 ≤ g/(2-g) ∧ g/(2-g) ≤ g := by
  have hd : 0 < 2-g := by linarith
  constructor
  · apply (le_div_iff₀ hd).2
    nlinarith
  · apply (div_le_iff₀ hd).2
    nlinarith [mul_nonneg h0 (sub_nonneg.mpr h1)]

theorem quotient_difference (g h : ℝ) (hg : g ≤ 1) (hh : h ≤ 1) :
    g/(2-g)-h/(2-h)=2*(g-h)/((2-g)*(2-h)) := by
  have hg' : 2-g ≠ 0 := by linarith
  have hh' : 2-h ≠ 0 := by linarith
  field_simp
  ring

theorem quotient_indicator (e : ℝ) (he : e = 0 ∨ e = 1) : e/(2-e)=e := by
  rcases he with rfl | rfl <;> norm_num

#print axioms quotient_bounds
#print axioms quotient_difference
#print axioms quotient_indicator
end EffectiveApertureFinite
