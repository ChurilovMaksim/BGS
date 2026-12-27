import Mathlib.Tactic

/-! Reusable scalar guards for historical signed lower bounds. These are
    not formalizations of the operator/cluster-expansion hypotheses. -/
namespace Bgs.LegacyAuditPositivePart

/-- An amplitude has a nonnegative modulus. A signed lower bound can be
squared only after clipping at zero (or verifying its nonnegativity). -/
theorem squared_positive_part {a l : ℝ} (ha : 0 ≤ a) (hl : l ≤ a) :
    (max 0 l)^2 ≤ a^2 := by
  have hmax : max 0 l ≤ a := max_le ha hl
  have hnonneg : 0 ≤ max 0 l := le_max_left _ _
  have hp := mul_nonneg (sub_nonneg.mpr hmax) (add_nonneg ha hnonneg)
  nlinarith

/-- Explicit falsifier of squaring a negative lower bound. -/
theorem negative_lower_bound_counterexample :
    (-3 : ℚ) ≤ 0 ∧ ¬ ((-3 : ℚ)^2 ≤ 0^2) := by norm_num

/-- The finite counting bound is valid at the claimed threshold only for
nonnegative lower estimates; this scalar lemma isolates that requirement. -/
theorem nonnegative_lower_bound_square {a l : ℝ} (hl0 : 0 ≤ l)
    (hl : l ≤ a) : l^2 ≤ a^2 := by
  have ha : 0 ≤ a := le_trans hl0 hl
  have hp := mul_nonneg (sub_nonneg.mpr hl) (add_nonneg ha hl0)
  nlinarith

/-- TRACE-275: actual squares can offset a negative cross contribution
without satisfying the conservative scale from the relaxed envelope. -/
theorem actual_square_offset_counterexample :
    (2 : ℚ) * 7 * (2-3) / 7 = -2 ∧
    (2 : ℚ)^2 + (-3 : ℚ)^2 = 13 ∧
    (7 : ℚ) < 4 * 7^2 / 2 := by norm_num

/-- TRACE-275: complete the square for one real coordinate. -/
theorem quadratic_floor_real (x z : ℝ) :
    2*z*x+x^2 = (x+z)^2-z^2 := by ring

end Bgs.LegacyAuditPositivePart
