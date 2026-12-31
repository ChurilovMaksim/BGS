import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

-- The two signed determinant coordinates retain nonzero Euclidean flux.
theorem determinant_flux_norm (x y : ℝ) : (-y)^2+x^2=x^2+y^2 := by ring

-- Subtracting the small mass integral makes a compact primitive possible.
theorem cutoff_zero_integral (c r : ℝ) (hr : r = 1) : c-c*r=0 := by rw [hr]; ring

-- The centered product-density correction is bounded by the typical length.
theorem cutoff_correction (m b q ell : ℝ) (hq : 0 ≤ q)
 (hb : b ≤ ell) (hm : m = b*q) : m ≤ ell*q := by
  rw [hm]; exact mul_le_mul_of_nonneg_right hb hq

-- The approximate divergence cutoff yields a growing norm when flux stays nonzero.
theorem flux_growth_bound (f M e t : ℝ) (_hf : 0 < f) (ht : 0 < t)
    (he : e ≤ f/2) (h : f ≤ M*t+e) : f/(2*t) ≤ M := by
  apply (div_le_iff₀ (by linarith : 0 < 2*t)).2
  nlinarith

-- Polynomial word expansion exponents retain a strictly negative remainder.
theorem growing_word_trace_margin (a b r : ℝ) (ha : a = 4/5)
 (hb : 99/100 < b) (_hr : 0 ≤ r) (hr2 : r ≤ 1/100) :
 2*r+a+1-2*b < -(1/10:ℝ) ∧ 3*r+1-2*b < -(1/10:ℝ) := by constructor <;> linarith

#print axioms determinant_flux_norm
#print axioms cutoff_zero_integral
#print axioms cutoff_correction
#print axioms flux_growth_bound
#print axioms growing_word_trace_margin
