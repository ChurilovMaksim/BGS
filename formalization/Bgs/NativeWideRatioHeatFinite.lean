import Mathlib

namespace NativeWideRatioHeatFinite

theorem pairComparable (A B : ℝ) (hA : 0 < A) (hB : 0 < B)
    (h : B ≤ 2*A) : 1/A^4 ≤ 4/(A^2*B^2) := by
  have hsq : B^2 ≤ 4*A^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ B+2*A by positivity)]
  apply (div_le_div_iff₀ (by positivity : 0 < A^4) (by positivity : 0 < A^2*B^2)).2
  nlinarith [mul_nonneg (sq_nonneg A) (sub_nonneg.mpr hsq)]

theorem pairNonComparable (A B : ℝ) (hA : 0 < A) (hB : 0 < B)
    (h : A ≤ B) : 1/(A*B^3) ≤ 1/(A^2*B^2) := by
  apply (div_le_div_iff₀ (by positivity : 0 < A*B^3) (by positivity : 0 < A^2*B^2)).2
  nlinarith [mul_nonneg (show 0 ≤ A*B^2 by positivity) (sub_nonneg.mpr h)]

theorem screenedBulk (a b R H : ℝ) (_ha : 0 < a) (hb : 0 < b) (hR : 0 ≤ R)
    (h : a*H*R ≤ b) : a/b^3*(H*R^2) ≤ R/b^2 := by
  have h' := mul_le_mul_of_nonneg_right h hR
  apply (le_div_iff₀ (by positivity : 0 < b^2)).2
  field_simp [ne_of_gt hb]
  nlinarith

theorem diffusionScale (a b : ℝ) (hb : 0 < b) (ha : 2*a ≤ b) : a/b^2 ≤ 1/(2*b) := by
  apply (div_le_div_iff₀ (by positivity : 0 < b^2) (by positivity : 0 < 2*b)).2
  nlinarith [mul_le_mul_of_nonneg_right ha (le_of_lt hb)]

theorem positiveWeightedCutoff {ι : Type*} (s : Finset ι) (x w : ι → ℝ)
    (c : ℝ) (hc : 0 < c) (hx : ∀ i ∈ s, 0 ≤ x i) (hw : ∀ i ∈ s, c ≤ w i) :
    ∑ i ∈ s, x i ≤ (∑ i ∈ s, w i*x i)/c := by
  apply (le_div_iff₀ hc).2
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum (fun i hi => by rw [mul_comm (x i) c]; exact mul_le_mul_of_nonneg_right (hw i hi) (hx i hi))

#print axioms pairComparable
#print axioms pairNonComparable
#print axioms screenedBulk
#print axioms diffusionScale
#print axioms positiveWeightedCutoff

end NativeWideRatioHeatFinite
