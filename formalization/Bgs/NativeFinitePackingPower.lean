import Mathlib

open scoped BigOperators

namespace Bgs.NativeFinitePackingPower

/-- Finite packing step: sufficiently many selected labels carry sufficiently
large nonnegative displacement, so their p-cost controls the cluster size.
This is only the finite summation inequality, not the analytic transfer theorem. -/
theorem finitePackingPower
    {ι : Type*} [DecidableEq ι]
    (I J : Finset ι) (hJI : J ⊆ I)
    (d : ι → ℝ) (hd : ∀ i ∈ I, 0 ≤ d i)
    (n M : ℝ) (hn : 0 ≤ n) (hM : 0 ≤ M) (p : ℕ)
    (hlarge : ∀ i ∈ J, n ≤ (16 * M) * d i)
    (hcard : 3 * n ≤ 4 * (J.card : ℝ)) :
    3 * n ^ (p + 1) ≤
      4 * ((16 * M) ^ p * ∑ i ∈ I, d i ^ p) := by
  have ha : 0 ≤ 16 * M := mul_nonneg (by norm_num) hM
  have hpnt : ∀ i ∈ J, n ^ p ≤ (16 * M) ^ p * d i ^ p := by
    intro i hi
    rw [← mul_pow]
    exact pow_le_pow_left₀ hn (hlarge i hi) p
  have hsub :
      (J.card : ℝ) * n ^ p ≤ (16 * M) ^ p * ∑ i ∈ J, d i ^ p := by
    calc
      (J.card : ℝ) * n ^ p = ∑ _i ∈ J, n ^ p := by
        simp [nsmul_eq_mul]
      _ ≤ ∑ i ∈ J, (16 * M) ^ p * d i ^ p :=
        Finset.sum_le_sum hpnt
      _ = (16 * M) ^ p * ∑ i ∈ J, d i ^ p := by
        rw [Finset.mul_sum]
  have hmono : (∑ i ∈ J, d i ^ p) ≤ ∑ i ∈ I, d i ^ p := by
    apply Finset.sum_le_sum_of_subset_of_nonneg hJI
    intro i hi _
    exact pow_nonneg (hd i hi) _
  have hsub' :
      (J.card : ℝ) * n ^ p ≤ (16 * M) ^ p * ∑ i ∈ I, d i ^ p :=
    hsub.trans (mul_le_mul_of_nonneg_left hmono (pow_nonneg ha _))
  calc
    3 * n ^ (p + 1) = (3 * n) * n ^ p := by
      rw [pow_succ]
      ring
    _ ≤ (4 * (J.card : ℝ)) * n ^ p :=
      mul_le_mul_of_nonneg_right hcard (pow_nonneg hn _)
    _ = 4 * ((J.card : ℝ) * n ^ p) := by ring
    _ ≤ 4 * ((16 * M) ^ p * ∑ i ∈ I, d i ^ p) :=
      mul_le_mul_of_nonneg_left hsub' (by norm_num)

#print axioms finitePackingPower

end Bgs.NativeFinitePackingPower
