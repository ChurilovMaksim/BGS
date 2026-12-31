import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

-- Same-cell matching lower bound from finite Cauchy (algebraic final step).
theorem pigeonhole_lower (s d : ℝ) (hd : 0 < d) (h : 1 ≤ s*d) : 1/d ≤ s := (div_le_iff₀ hd).2 h

-- Exact preserved conditioning keeps the RN ratio unchanged.
theorem conditioned_ratio (x y Z : ℝ) (hy : y ≠ 0) (hZ : Z ≠ 0) : (x/Z)/(y/Z)=x/y := by field_simp

-- Product-frame density converts rare mass to a small quantum mass.
theorem density_bound (a b C : ℝ) (hC : 0 ≤ C) (h : a ≤ b) : C*a ≤ C*b := mul_le_mul_of_nonneg_left h hC

#print axioms pigeonhole_lower
#print axioms conditioned_ratio
#print axioms density_bound
