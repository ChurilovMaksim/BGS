import Mathlib
/-! Narrow algebra only; no native high bridge theorem or asymptotic law. -/
namespace Bgs.NativeTwoColorLogBudgetFinite
theorem high_character_floor (x : ℝ) :
    -2 ≤ x^2-4*x+2 := by nlinarith [sq_nonneg (x-2)]
theorem panel_self_pair (N J : ℝ) (hJ : J > 0) :
    (N^4-4*N^2+2)/J-2*(J-1)/J = (N^2-2)^2/J-2 := by
  field_simp
  ring
theorem rare_gate_deficit (e : ℝ) : 1-(1-4*e)^2 ≤ 8*e := by nlinarith [sq_nonneg e]
theorem scalar_variance_port (x y : ℝ) : 0 ≤ (x-y)^2 := sq_nonneg _
theorem residual_combination (a b c : ℝ) (ha : |a| ≤ c) (hb : |b| ≤ c) :
    |a-2*b| ≤ 3*c := by
  calc
    |a-2*b| ≤ |a| + |2*b| := abs_sub _ _
    _ = |a|+2*|b| := by rw [abs_mul, abs_of_nonneg (by norm_num : (0:ℝ)≤2)]
    _ ≤ 3*c := by linarith
#print axioms high_character_floor
#print axioms panel_self_pair
#print axioms rare_gate_deficit
#print axioms scalar_variance_port
#print axioms residual_combination
end Bgs.NativeTwoColorLogBudgetFinite
