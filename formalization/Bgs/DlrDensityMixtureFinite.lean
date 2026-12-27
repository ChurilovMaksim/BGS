import Mathlib
/-! Narrow finite density-mixture inequalities; not DLR classification or Cotlar convergence. -/
namespace Bgs.DlrDensityMixtureFinite
open scoped BigOperators
theorem pair_ramp_upper (m t : ℝ) : min m t ≤ m := min_le_left _ _
theorem pair_ramp_deficit (m t : ℝ) : m-min m t = max (m-t) 0 := by
  rcases le_total m t with h|h
  · rw [min_eq_left h,max_eq_right (sub_nonpos.mpr h)]
    ring
  · rw [min_eq_right h,max_eq_left (sub_nonneg.mpr h)]
theorem plateau_if_below (m t : ℝ) (h : m ≤ t) : min m t = m := min_eq_left h
theorem weighted_ramp_cap {ι : Type*} (s : Finset ι) (w m : ι → ℝ)
    (t : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i*min (m i) t) ≤ ∑ i ∈ s, w i*m i := by
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (min_le_left _ _) (hw i hi))
theorem count_deviation_triangle (x y : ℝ) :
    |x-1| ≤ |x-y|+|y-1| := by
  calc
    |x-1| = |(x-y)+(y-1)| := by congr 1 <;> ring
    _ ≤ |x-y|+|y-1| := abs_add_le _ _
#print axioms pair_ramp_upper
#print axioms pair_ramp_deficit
#print axioms plateau_if_below
#print axioms weighted_ramp_cap
#print axioms count_deviation_triangle
end Bgs.DlrDensityMixtureFinite
