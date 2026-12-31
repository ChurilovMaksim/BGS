import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

-- Four equal normalized profiles cancel after signed combination.
theorem common_profile_cancel (p : ℝ) : p-p-p+p=0 := by ring

-- Quantitative base modulus exponent is strictly positive in the literal margin.
theorem base_holder_margin (a b : ℝ) (hb : 0 < b) (ha : 98/100 ≤ a/b) : 32/100 < a/(2*b+a) := by
  have h : (98/100:ℝ)*b ≤ a := (le_div_iff₀ hb).1 ha
  have hp : 0 < 2*b+a := by linarith
  apply (lt_div_iff₀ hp).2
  linarith

-- Structural residual at the selected physical scale is below the directional aperture exponent.
theorem residual_scale_margin (p : ℝ) (hp : 5/4 ≤ p) : 11/20 < p/2 := by linarith

-- Density trim with two-sided all-four coincidence.
theorem trim_exponent (g : ℝ) (hg : 1/3 < g) : 4-12*g < 0 := by linarith

-- A pair marginal with polynomial density saving permits pair synchronization trim.
theorem pair_trim_exponent (g k : ℝ) (hg : (2-k)/4 < g) : 2-k-4*g < 0 := by linarith

#print axioms common_profile_cancel
#print axioms base_holder_margin
#print axioms residual_scale_margin
#print axioms trim_exponent
#print axioms pair_trim_exponent
