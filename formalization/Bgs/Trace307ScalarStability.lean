import Mathlib

/-! TRACE-307 scalar stability bridge.
Complex quotient and product/cube disk radii are generic mathematical lemmas.
They do not certify any particular floating-point vector, spectral projector,
chain, historical receipt, or N21 full-operator assumption. -/
set_option autoImplicit false
namespace Bgs.Trace307ScalarStability

/-- The quotient comparison used after phase-aligning old and fresh witnesses.
`a` bounds numerator difference, `b` denominator difference, `c` the fresh
quotient magnitude. The lower denominator bound concerns the *old* quotient. -/
theorem quotient_error (n₀ n₁ d₀ d₁ : ℂ) (a b c L : ℝ)
    (hd₀ : d₀ ≠ 0) (hL : 0 < L) (hden : L ≤ ‖d₁‖)
    (ha : ‖n₁ - n₀‖ ≤ a) (hb : ‖d₁ - d₀‖ ≤ b)
    (hc : ‖n₀ / d₀‖ ≤ c) :
    ‖n₁ / d₁ - n₀ / d₀‖ ≤ (a + c * b) / L := by
  have hd₁ : d₁ ≠ 0 := by
    intro h
    rw [h, norm_zero] at hden
    linarith
  have hbn : 0 ≤ b := (norm_nonneg _).trans hb
  have hcn : 0 ≤ c := (norm_nonneg _).trans hc
  have han : 0 ≤ a := (norm_nonneg _).trans ha
  have heq : n₁ / d₁ - n₀ / d₀ =
      (n₁ - n₀ - (n₀ / d₀) * (d₁ - d₀)) / d₁ := by
    field_simp [hd₀, hd₁] <;> ring
  rw [heq, norm_div]
  calc
    _ ≤ (‖n₁ - n₀‖ + ‖(n₀ / d₀) * (d₁ - d₀)‖) / ‖d₁‖ := by
      exact div_le_div_of_nonneg_right (norm_sub_le _ _) (norm_nonneg _)
    _ ≤ (a + c*b) / ‖d₁‖ := by
      apply div_le_div_of_nonneg_right _ (norm_nonneg _)
      rw [norm_mul]
      exact add_le_add ha (mul_le_mul hc hb (norm_nonneg _) hcn)
    _ ≤ (a + c*b) / L := by
      exact div_le_div_of_nonneg_left (by positivity) hL hden

/-- Separate quotient perturbation and its certified fresh midpoint disk. -/
theorem quotient_disk (n₀ n₁ d₀ d₁ p : ℂ) (a b R L : ℝ)
    (hd₀ : d₀ ≠ 0) (hL : 0 < L) (hden : L ≤ ‖d₁‖)
    (ha : ‖n₁ - n₀‖ ≤ a) (hb : ‖d₁ - d₀‖ ≤ b)
    (hmid : ‖n₀ / d₀ - p‖ ≤ R) :
    ‖n₁ / d₁ - p‖ ≤ R + (a + (‖p‖+R)*b)/L := by
  have hc : ‖n₀ / d₀‖ ≤ ‖p‖ + R := by
    calc
      _ = ‖p + (n₀ / d₀ - p)‖ := by
        congr 1 <;> ring
      _ ≤ ‖p‖ + ‖n₀ / d₀ - p‖ := norm_add_le _ _
      _ ≤ _ := add_le_add_left hmid _
  have hq := quotient_error n₀ n₁ d₀ d₁ a b (‖p‖+R) L hd₀ hL hden ha hb hc
  calc
    _ = ‖(n₁/d₁ - n₀/d₀) + (n₀/d₀ - p)‖  := by
      congr 1 <;> ring
    _ ≤ ‖n₁/d₁ - n₀/d₀‖ + ‖n₀/d₀ - p‖ := norm_add_le _ _
    _ ≤ _ := by linarith

/-- Complex disk product, with no inflation to a rectangular box. -/
theorem product_disk (p q x y : ℂ) (R S : ℝ)
    (hx : ‖x-p‖ ≤ R) (hy : ‖y-q‖ ≤ S) :
    ‖x*y-p*q‖ ≤ ‖p‖*S + ‖q‖*R + R*S := by
  rw [show x*y-p*q = p*(y-q)+(x-p)*q+(x-p)*(y-q) by ring]
  calc
    _ ≤ ‖p*(y-q)+(x-p)*q‖ + ‖(x-p)*(y-q)‖ := norm_add_le _ _
    _ ≤ ‖p*(y-q)‖ + ‖(x-p)*q‖ + ‖(x-p)*(y-q)‖ :=
      add_le_add_right (norm_add_le _ _) _
    _ ≤ _ := by
      simp only [norm_mul]
      have hR : 0 ≤ R := (norm_nonneg _).trans hx
      have hS : 0 ≤ S := (norm_nonneg _).trans hy
      calc
        _ ≤ ‖p‖*S + R*‖q‖ + R*S := by gcongr
        _ = _ := by ring

/-- Cubic disk propagation by the exact binomial, as used in each window. -/
theorem cube_disk (p x : ℂ) (R : ℝ) (hx : ‖x-p‖ ≤ R) :
    ‖x^3-p^3‖ ≤ 3*‖p‖^2*R + 3*‖p‖*R^2 + R^3 := by
  rw [show x^3-p^3 = 3*p^2*(x-p)+3*p*(x-p)^2+(x-p)^3 by ring]
  calc
    _ ≤ ‖3*p^2*(x-p)+3*p*(x-p)^2‖ + ‖(x-p)^3‖ := norm_add_le _ _
    _ ≤ ‖3*p^2*(x-p)‖ + ‖3*p*(x-p)^2‖ + ‖(x-p)^3‖ :=
      add_le_add_right (norm_add_le _ _) _
    _ ≤ _ := by
      have hR : 0 ≤ R := (norm_nonneg _).trans hx
      norm_num [norm_mul, norm_pow, Complex.norm_natCast] <;> gcongr

/-- Final pair-minus-product discrepancy. The independent disk certificate
may use this to avoid the extra factor incurred by Cartesian interval boxes. -/
theorem pair_minus_product_disk (p q s x y z : ℂ) (A B C : ℝ)
    (hx : ‖x-p‖ ≤ A) (hy : ‖y-q‖ ≤ B) (hz : ‖z-s‖ ≤ C) :
    ‖x-y*z‖ ≤ ‖p-q*s‖+A+‖q‖*C+‖s‖*B+B*C := by
  have hp := product_disk q s y z B C hy hz
  rw [show x-y*z = (p-q*s)+((x-p)-(y*z-q*s)) by ring]
  calc
    _ ≤ ‖p-q*s‖ + ‖(x-p)-(y*z-q*s)‖ := norm_add_le _ _
    _ ≤ ‖p-q*s‖ + (‖x-p‖+‖y*z-q*s‖) :=
      add_le_add_left (norm_sub_le _ _) _
    _ ≤ _ := by linarith

/-- Conservative old coordinate projection residual cap in the standing
receipt/roundoff model; no measurement of missing historical vectors. -/
theorem residual_slack :
    (28 : ℚ) * (1+1e-11) * 2.3e-11 < 1e-9 := by norm_num

/-- Both independently supplied outward upper bounds fit the historical cap. -/
theorem aggregate_slack :
    (5.144360243251696e-7 : ℚ) < 5.14476e-7 ∧
    (5.144585653938547e-7 : ℚ) < 5.14476e-7 := by norm_num

#print axioms quotient_error
#print axioms quotient_disk
#print axioms product_disk
#print axioms cube_disk
#print axioms pair_minus_product_disk
#print axioms residual_slack
#print axioms aggregate_slack
end Bgs.Trace307ScalarStability
