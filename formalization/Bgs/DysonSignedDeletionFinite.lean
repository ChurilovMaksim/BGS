import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

/-! Finite real-valued mathematical constituents, not the circular SDE or any limiting law. -/
namespace Bgs.DysonSignedDeletionFinite
open scoped BigOperators

/-- The dissipative sign in a single chamber, independent of the actual kernel formula. -/
theorem pair_dissipation {I : Set ℝ} (K S : ℝ → ℝ) (hK : AntitoneOn K I) (hS : Monotone S)
    (x₁ x₂ y₁ y₂ : ℝ) (hx : x₁ - x₂ ∈ I) (hy : y₁ - y₂ ∈ I) :
    (S (x₁ - y₁) - S (x₂ - y₂)) * (K (x₁ - x₂) - K (y₁ - y₂)) ≤ 0 := by
  rcases le_total (x₁ - y₁) (x₂ - y₂) with h | h
  · have h' : x₁ - x₂ ≤ y₁ - y₂ := by linarith
    exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (hS h)) (sub_nonneg.mpr (hK hx hy h'))
  · have h' : y₁ - y₂ ≤ x₁ - x₂ := by linarith
    exact mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr (hS h)) (sub_nonpos.mpr (hK hy hx h'))

/-- No independence between a mark and its bin count: the quarter-power estimate before taking roots. -/
theorem arbitrary_marks_interpolation {ι : Type*} (s : Finset ι) (g h : ι → ℝ)
    (hg : ∀ i ∈ s, 0 ≤ g i) (hgh : ∀ i ∈ s, g i ≤ h i) :
    (∑ i ∈ s, g i ^ 2)^2 ≤ (∑ i ∈ s, g i) * ∑ i ∈ s, h i ^ 3 := by
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s hg
  · intro i hi; exact pow_nonneg ((hg i hi).trans (hgh i hi)) _
  · intro i hi
    calc (g i^2)^2 = g i * g i^3 := by ring
         _ ≤ g i * h i^3 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (hg i hi) (hgh i hi) 3) (hg i hi)

/-- Even a largest, configuration-dependent selected set obeys the near-pole row bound. -/
theorem arbitrary_subset_rows {ι : Type*} (D A : Finset ι) (hDA : D ⊆ A) (H : ι → ℝ) :
    (∑ i ∈ D, H i)^2 ≤ (D.card : ℝ) * ∑ i ∈ A, H i^2 := by
  have h : (∑ i ∈ D, H i)^2 ≤ (D.card : ℝ) * ∑ i ∈ D, H i^2 := by
    simpa using Finset.sum_mul_sq_le_sq_mul_sq D (fun _ => (1:ℝ)) H
  exact h.trans (mul_le_mul_of_nonneg_left (Finset.sum_le_sum_of_subset_of_nonneg hDA
    (fun i _ _ => sq_nonneg (H i))) (by positivity))

/-- The occupied and missing mode signs in the extended kernel give damping in covariance. -/
theorem occupied_empty_exponential (t ea eb : ℝ) (ht : 0 ≤ t) (hab : ea ≤ eb) :
    Real.exp (t*ea) * Real.exp (-t*eb) ≤ 1 := by
  rw [← Real.exp_add, Real.exp_le_one_iff]
  nlinarith [mul_nonneg ht (sub_nonneg.mpr hab)]

/-- Products at two times telescope without independence assumptions. -/
theorem common_path_product_error (a b c d : ℝ) (hb : |b| ≤ 1) (hc : |c| ≤ 1) :
    |a*b-c*d| ≤ |a-c|+|b-d| := by
  calc |a*b-c*d| = |(a-c)*b+c*(b-d)| := by congr 1; ring
       _ ≤ |(a-c)*b|+|c*(b-d)| := abs_add_le _ _
       _ = |a-c| * |b|+|c| * |b-d| := by rw [abs_mul,abs_mul]
       _ ≤ |a-c| *1+1* |b-d| := by gcongr
       _ = _ := by ring

end Bgs.DysonSignedDeletionFinite
