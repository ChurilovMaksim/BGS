import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Bgs.NativeFirstUnequalShell

/-- Reopening up to two physical holes changes the number of genuine
one-step prefactors and integrated variables equally (doubled powers). -/
theorem reopened_saddle_power (t : ℤ) : (2+t)-(7+t) = -5 := by omega

/-- A selected genuine ordinary exclusive edge keeps its mixed pivot
invertible after the up-to-two signed 1/24 diagonal corrections. -/
theorem signed_schur_margin (a b : ℝ) (ha : |a|≤1/12) (hb : |b|≤1/12) :
    (1/18:ℝ)≤1/16-a*b := by
  have hp : |a*b| ≤ (1/12:ℝ)*(1/12) := by
    rw [abs_mul]
    exact mul_le_mul ha hb (abs_nonneg _) (by norm_num)
  linarith [le_abs_self (a*b)]

/-- A marked forward mixed-arc row contracts exactly to the native
one-step diagonal. This is not a trace-only replacement. -/
theorem marked_arc_row {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι)
    (hx : x∈s) (U : ι→ι→ℂ)
    (hU : ∀ z∈s, (∑ y∈s, U z y * star (U x y)) = if z=x then 1 else 0) :
    (∑ y∈s,(∑ z∈s, U x z * U z y) * star (U x y)) = U x x := by
  simp_rw [Finset.sum_mul, mul_assoc]
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum]
  calc
    _ = ∑ z∈s, U x z * (if z=x then 1 else 0) := by
      apply Finset.sum_congr rfl
      intro z hz
      rw [hU z hz]
    _ = U x x := by simp [mul_ite,hx]

/-- Passing from the Gram square to the unequal charge requires
subtracting the complete diagonal at the ORIGINAL multiplicity. -/
theorem hardy_subtraction (gram correction diag m : ℝ) :
    gram-diag=(gram-m^2)+(m^2-m*correction)+(m*correction-diag) := by ring

/-- Polynomial grouping: at most one nonintegrable special positive
edge, and a prescribed repeated pair can additionally cost four. -/
theorem repeat_candidate_cost (d n : ℕ) (h : d≤12*n+1+4) : d≤12*n+5 := by omega

end Bgs.NativeFirstUnequalShell

#print axioms Bgs.NativeFirstUnequalShell.reopened_saddle_power
#print axioms Bgs.NativeFirstUnequalShell.signed_schur_margin
#print axioms Bgs.NativeFirstUnequalShell.marked_arc_row
#print axioms Bgs.NativeFirstUnequalShell.hardy_subtraction
#print axioms Bgs.NativeFirstUnequalShell.repeat_candidate_cost
