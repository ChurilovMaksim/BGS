import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
# Rational boundary of the even Pell void certificate

Only the Pell dimension, rational block comparisons, tail and final
inequality are formalized here. The supplied block variances are inputs.
No unitary, eigenphases, or probability theorem is declared in this file.
-/

namespace Bgs.EvenPellVoidArithmetic

def pell : ℕ → ℕ × ℕ
  | 0 => (1, 0)
  | k + 1 => let (u, v) := pell k; (u + 2 * v, u + v)

def dimension : ℕ := 2 * (pell 203).1

set_option maxRecDepth 4096 in
theorem dimension_exact :
    dimension = 505200909329229109407039540510101653069230069294423132385919272505712293741678 := by
  rfl

theorem block_squares :
    (442413708 : ℚ) / 4000^2 < (53/10)^2 ∧
    (449016896 : ℚ) / 4000^2 < (53/10)^2 := by
  norm_num

theorem finite_inputs :
    (dimension : ℚ) / 10^80 < 506/100000 ∧
    6 * 2000 * (dimension : ℚ) * 68^2 * 6^67 / 10^160 < 1/10^22 ∧
    406 / (dimension : ℚ) < 1/10000 := by
  rw [dimension_exact]
  norm_num

theorem delta_upper :
    (6 : ℚ) * (53/10) * (506/100000) + 1/10^22 < 161/1000 := by
  norm_num

theorem folded_probability_bound (δ x : ℚ)
    (δ_nonneg : 0 ≤ δ) (δ_upper : δ ≤ 161/1000) (x_upper : x ≤ 1/10000) :
    73/100 < 1 - 1/5 - x - δ^2 / (19/50) := by
  have h : δ^2 ≤ (161/1000 : ℚ)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr δ_upper)
      (show 0 ≤ δ + 161/1000 by linarith)]
  have hd := div_le_div_of_nonneg_right h (show (0 : ℚ) ≤ 19/50 by norm_num)
  norm_num at hd ⊢
  linarith

end Bgs.EvenPellVoidArithmetic

#print axioms Bgs.EvenPellVoidArithmetic.dimension_exact
#print axioms Bgs.EvenPellVoidArithmetic.finite_inputs
#print axioms Bgs.EvenPellVoidArithmetic.folded_probability_bound
