import Mathlib.Tactic

/-! Finite numerical and algebraic constituents, not proofs of the
    Arb matrix enclosures or polymer-gas identification. -/
namespace Bgs.LegacyCertificateArithmetic

/-- The conservative lower interval endpoints suffice for the growth bound. -/
theorem dominant_product_lower : (19154712 : ℚ) / 10000000 *
    (128359503 : ℚ) / 100000000 ≥ 24586893 / 10000000 := by norm_num

theorem previous_growth_factor : (24586893 : ℚ) / 10000000 /
    ((24142136 : ℚ) / 10000000) ≥ (10184224 : ℚ) / 10000000 := by norm_num

/-- Model charge dominates all fourteen translated model-neighbor budgets. -/
theorem model_charge (U c : ℝ) (hU : 0 ≤ U)
    (hc : 12 / 5 * U ≤ c) : 14 * U ≤ 7 * c := by linarith

/-- The doubled-wall decorated budget implies one bad charge. -/
theorem bad_charge (l S S1 k a : ℝ)
    (hl : 5 ≤ l) (h1 : 0 ≤ S1) (hk : 0 ≤ k)
    (h : S + (S1 + 12*k)/5 ≤ a) :
    l*S + S1 + k*(l+7) ≤ a*l := by
  have hl' : 0 ≤ l := by linarith
  have hh := mul_le_mul_of_nonneg_right h hl'
  have h2 := mul_nonneg (sub_nonneg.mpr hl) h1
  have h3 := mul_nonneg (sub_nonneg.mpr hl) hk
  nlinarith

end Bgs.LegacyCertificateArithmetic
