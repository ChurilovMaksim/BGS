import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.CriticalPhasePath
open scoped BigOperators

theorem finite_quadratic_variation {ι : Type*} (s : Finset ι) (D : ι → ℝ)
    (η : ℝ) (h : ∀ i ∈ s, |D i| ≤ η) :
    ∑ i ∈ s, (D i)^2 ≤ η * ∑ i ∈ s, |D i| := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have hh : |D i| * |D i| ≤ η * |D i| :=
    mul_le_mul_of_nonneg_right (h i hi) (abs_nonneg _)
  rw [← sq_abs]
  simpa [pow_two] using hh

theorem weighted_bad_visitor {ι : Type*} (s : Finset ι) (count energy : ι → ℝ)
    (C : ℝ) (h : ∀ i ∈ s, count i ≤ C * energy i) :
    ∑ i ∈ s, count i ≤ C * ∑ i ∈ s, energy i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum h

theorem centered_test_current {ι : Type*} (s : Finset ι) (v : ι → ℝ)
    (w : ℝ) (h : ∑ i ∈ s, v i = 0) : ∑ i ∈ s, w*v i = 0 := by
  rw [← Finset.mul_sum, h, mul_zero]

#print axioms finite_quadratic_variation
#print axioms weighted_bad_visitor
#print axioms centered_test_current
end Bgs.CriticalPhasePath
