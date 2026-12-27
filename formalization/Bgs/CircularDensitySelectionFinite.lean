import Mathlib
/-! Exact finite algebra behind shielding/density selection. No analytic Herglotz,
ergodic, KMD OPE, or full DLR theorem is asserted to be formalized. -/
namespace Bgs.CircularDensitySelectionFinite
open scoped BigOperators

theorem reciprocal_gap (m : ℝ) (hm : 0 < m) :
    (m-1)^2/m = m+1/m-2 := by
  field_simp [ne_of_gt hm]
  <;> ring

theorem positive_density_from_two_caps (m : ℝ) (hm : 0 < m)
    (hmean : m ≤ 1) (hinv : 1/m ≤ 1) : m=1 := by
  have x := (div_le_iff₀ hm).1 hinv
  linarith

theorem finite_density_selection {ι : Type*} (s : Finset ι) (w m : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hm : ∀ i ∈ s, 0 < m i)
    (hmass : ∑ i ∈ s, w i = 1)
    (hmean : ∑ i ∈ s, w i*m i ≤ 1)
    (hinv : ∑ i ∈ s, w i*(1/m i) ≤ 1)
    (j : ι) (hj : j ∈ s) (hwj : 0 < w j) : m j=1 := by
  let f := fun i => w i*((m i-1)^2/m i)
  have hn : ∀ i ∈ s, 0 ≤ f i := fun i hi =>
    mul_nonneg (hw i hi) (div_nonneg (sq_nonneg _) (hm i hi).le)
  have hsum : ∑ i ∈ s, f i = (∑ i ∈ s, w i*m i) +
      (∑ i ∈ s, w i*(1/m i)) - 2*∑ i ∈ s, w i := by
    calc
      _ = ∑ i ∈ s, (w i*m i + w i*(1/m i) - 2*w i) := by
        apply Finset.sum_congr rfl
        intro i hi
        dsimp [f]
        rw [reciprocal_gap _ (hm i hi)]
        ring
      _ = _ := by simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]
  have hnon : 0 ≤ ∑ i ∈ s, f i := Finset.sum_nonneg hn
  have hzero : ∑ i ∈ s, f i = 0 := by linarith
  have hjle : f j ≤ ∑ i ∈ s, f i := Finset.single_le_sum hn hj
  have hjzero : f j=0 := by linarith [hn j hj]
  dsimp [f] at hjzero
  have hq : (m j-1)^2/m j=0 := (mul_eq_zero.mp hjzero).resolve_left (ne_of_gt hwj)
  have hsq : (m j-1)^2=0 := (div_eq_zero_iff.mp hq).resolve_right (ne_of_gt (hm j hj))
  nlinarith
theorem no_positive_atom_if_unbounded_test (w C : ℝ) (hw : 0 ≤ w)
    (h : ∀ R : ℝ, 0 ≤ R → w*R ≤ C) : w=0 := by
  by_contra hn
  have hp : 0 < w := lt_of_le_of_ne hw (Ne.symm hn)
  have H := h ((|C|+1)/w) (div_nonneg (by positivity) hp.le)
  field_simp [ne_of_gt hp] at H
  linarith [le_abs_self C]
#print axioms reciprocal_gap
#print axioms positive_density_from_two_caps
#print axioms finite_density_selection
#print axioms no_positive_atom_if_unbounded_test
end Bgs.CircularDensitySelectionFinite
