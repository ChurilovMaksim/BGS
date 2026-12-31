import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

-- Slow growth of Fourier derivative seminorm retains a positive escape exponent.
theorem slow_test_margin (b s k : ℝ) (h : s*(k+1) < b/2) : -b+s*(k+1) < -b/2 := by linarith

-- The primitive correction bound retains the tested derivative factor.
theorem cutoff_test_factor (d ell M : ℝ) (hM : 0 ≤ M) (h : d ≤ ell) : M*d ≤ M*ell := by
  exact mul_le_mul_of_nonneg_left h hM

-- Relative UV attenuation plus bounded scalar removal.
theorem center_escape (x y b c : ℝ) (hx : x ≤ b) (hy : y ≤ c) : x+y ≤ b+c := by linarith

#print axioms slow_test_margin
#print axioms cutoff_test_factor
#print axioms center_escape
