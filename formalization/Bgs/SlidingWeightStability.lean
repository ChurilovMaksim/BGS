import Mathlib
open scoped BigOperators
namespace Bgs.SlidingWeightStability

/-- Finite translation-weight estimate, conditional on the pointwise
difference bound and positive mass estimate. This is not a formalization
of the native spectral arc cap or Fejer large-sieve bound. -/
theorem finite_weighted_difference_bound {ι : Type*} (s : Finset ι)
    (f g a : ι → ℝ) (δ B : ℝ) (hδ : 0 ≤ δ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hfg : ∀ i ∈ s, |f i - g i| ≤ δ)
    (hB : (∑ i ∈ s, a i) ≤ B) :
    |(∑ i ∈ s, f i * a i) - (∑ i ∈ s, g i * a i)| ≤ δ * B := by
  classical
  have heq : (∑ i ∈ s, f i * a i) - (∑ i ∈ s, g i * a i) =
      ∑ i ∈ s, (f i - g i) * a i := by
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i hi
    ring
  rw [heq]
  calc
    |∑ i ∈ s, (f i - g i) * a i| ≤ ∑ i ∈ s, |(f i - g i) * a i| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, δ * a i := Finset.sum_le_sum fun i hi => by
      rw [abs_mul, abs_of_nonneg (ha i hi)]
      exact mul_le_mul_of_nonneg_right (hfg i hi) (ha i hi)
    _ = δ * (∑ i ∈ s, a i) := by rw [Finset.mul_sum]
    _ ≤ δ * B := mul_le_mul_of_nonneg_left hB hδ

#print axioms finite_weighted_difference_bound
end Bgs.SlidingWeightStability
