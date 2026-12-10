import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace Bgs.MesoscopicVelocity
open scoped BigOperators

theorem finite_positive_spectral_weight_cauchy {ι : Type*} (s : Finset ι)
    (w b : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i * b i)^2 ≤ (∑ i ∈ s, w i) * (∑ i ∈ s, w i * (b i)^2) := by
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s hw
  · intro i hi
    exact mul_nonneg (hw i hi) (sq_nonneg _)
  · intro i _
    have h : (w i*b i)^2 = w i*(w i*(b i)^2) := by ring
    exact h.le

#print axioms finite_positive_spectral_weight_cauchy
end Bgs.MesoscopicVelocity
