import Mathlib

/-! Rational-vector noncollinearity for the literal bare cat matrix.
Lattice covolumes, structural conjugacy and unsigned orbit coverage
remain analytic/arithmetic applications outside this finite lemma. -/
set_option autoImplicit false
namespace Bgs.NativeCatLatticeIndependence

theorem rational_quadratic_norm_ne_zero (x y : ℚ)
    (hxy : x ≠ 0 ∨ y ≠ 0) : x ^ 2 - 2 * y ^ 2 ≠ 0 := by
  intro h
  by_cases hy : y = 0
  · have hx : x ≠ 0 := hxy.resolve_right (not_not_intro hy)
    have hx2 : x ^ 2 = 0 := by simpa [hy] using h
    exact (pow_ne_zero 2 hx) hx2
  · have hyR : (y : ℝ) ≠ 0 := by exact_mod_cast hy
    have hR : (x : ℝ) ^ 2 = 2 * (y : ℝ) ^ 2 := by
      exact_mod_cast (sub_eq_zero.mp h)
    have hsq : Real.sqrt 2 = |(x : ℝ) / (y : ℝ)| := by
      rw [← Real.sqrt_sq_eq_abs, div_pow, hR, mul_div_assoc,
        div_self (pow_ne_zero 2 hyR), mul_one]
    apply irrational_sqrt_two
    refine ⟨|x / y|, ?_⟩
    rw [hsq]
    push_cast
    rfl

theorem cat_vector_det_ne_zero (x y : ℚ) (hxy : x ≠ 0 ∨ y ≠ 0) :
    x * (2 * x + 3 * y) - y * (3 * x + 4 * y) ≠ 0 := by
  intro h
  have hn : x ^ 2 - 2 * y ^ 2 = 0 := by nlinarith [h]
  exact rational_quadratic_norm_ne_zero x y hxy hn

#print axioms rational_quadratic_norm_ne_zero
#print axioms cat_vector_det_ne_zero
end Bgs.NativeCatLatticeIndependence
