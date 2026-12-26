import Mathlib
import Bgs.NativeSignedSoftBinGuard

/-!
Finite probability algebra for repeated analytic observations and their
binomial count compression. This module does not formalize hyperbolic
geometry, Hoeffding, complex contour estimates or graph transfer.
-/
set_option autoImplicit false
open scoped BigOperators

namespace Bgs.AnalyticLabelPartition

theorem word_mass {I B : Type*} [Fintype I] [Fintype B] [DecidableEq I]
    (f : I → B → ℝ) (h : ∀ i, (∑ b, f i b) = 1) :
    (∑ w : I → B, ∏ i, f i (w i)) = 1 := by
  classical
  calc
    (∑ w : I → B, ∏ i, f i (w i)) = ∏ i, ∑ b, f i b := by
      rw [Finset.prod_univ_sum, Fintype.piFinset_univ]
    _ = 1 := by simp [h]

/-- Expected reconstruction cost, given normalization and a bound on
bad-word probability. The cost may be any real upper-bounded quantity. -/
theorem weighted_cost_bound {I : Type*} [Fintype I]
    (p cost : I → ℝ) (bad : I → Prop) [DecidablePred bad]
    (ε B δ : ℝ) (hB : 0 ≤ B)
    (hp : ∀ i, 0 ≤ p i) (hmass : (∑ i, p i) = 1)
    (hbad : (∑ i, if bad i then p i else 0) ≤ δ)
    (hc : ∀ i, cost i ≤ ε + (if bad i then B else 0)) :
    (∑ i, p i * cost i) ≤ ε + B * δ := by
  classical
  calc
    _ ≤ ∑ i, p i * (ε + (if bad i then B else 0)) :=
      Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hc i) (hp i)
    _ = ε * (∑ i, p i) + B * (∑ i, if bad i then p i else 0) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i hi
      by_cases h : bad i <;> simp [h] <;> ring
    _ ≤ ε + B * δ := by
      rw [hmass, mul_one]
      exact add_le_add (le_refl ε) (mul_le_mul_of_nonneg_left hbad hB)

#print axioms word_mass
#print axioms weighted_cost_bound
end Bgs.AnalyticLabelPartition
