import Mathlib

open scoped BigOperators

namespace Bgs.NativeNormalFormFiniteKernels

/-- Exact commutator of two real-linear combinations in any real algebra.
This is the finite algebraic kernel of the corrected exponential normal form. -/
theorem realLinearCombinationCommutator
    {A : Type*} [Ring A] [Algebra ℝ A]
    (a b c d : ℝ) (X Y : A) :
    (a • X + b • Y) * (c • X + d • Y) -
        (c • X + d • Y) * (a • X + b • Y) =
      (a * d - b * c) • (X * Y - Y * X) := by
  simp only [add_mul, mul_add, smul_mul_assoc, mul_smul_comm,
    smul_smul, smul_sub, sub_smul]
  simp only [mul_comm c a, mul_comm c b, mul_comm d a, mul_comm d b]
  abel

/-- If Z(t) = t X + (t^2/2) C and Z'(t) = X + t C, then their
commutator is (t^2/2)[X,C].  No derivative or norm theorem is asserted here. -/
theorem correctedExponentCommutator
    {A : Type*} [Ring A] [Algebra ℝ A]
    (t : ℝ) (X C : A) :
    (t • X + (t ^ 2 / 2) • C) * (X + t • C) -
        (X + t • C) * (t • X + (t ^ 2 / 2) • C) =
      (t ^ 2 / 2) • (X * C - C * X) := by
  have h := realLinearCombinationCommutator t (t ^ 2 / 2) 1 t X C
  have hs : t * t - (t ^ 2 / 2) * 1 = t ^ 2 / 2 := by ring
  rw [hs] at h
  simpa only [one_smul] using h

/-- Finite power-cost bound for composed matchings. The hypothesis on z is
the ordinary triangle inequality applied label by label. The factor 2^p
is convenient rather than sharp; normalization by the number of labels
can be applied afterwards. -/
theorem finiteTrianglePowerCost
    {ι : Type*} [DecidableEq ι] (I : Finset ι)
    (x y z : ι → ℝ)
    (hx : ∀ i ∈ I, 0 ≤ x i)
    (hy : ∀ i ∈ I, 0 ≤ y i)
    (hz : ∀ i ∈ I, 0 ≤ z i)
    (htri : ∀ i ∈ I, z i ≤ x i + y i)
    (p : ℕ) :
    (∑ i ∈ I, z i ^ p) ≤
      (2 : ℝ) ^ p * ((∑ i ∈ I, x i ^ p) + (∑ i ∈ I, y i ^ p)) := by
  have hpnt : ∀ i ∈ I,
      z i ^ p ≤ (2 : ℝ) ^ p * (x i ^ p + y i ^ p) := by
    intro i hi
    rcases le_total (x i) (y i) with hxy | hyx
    · have hzy : z i ≤ 2 * y i := by linarith [htri i hi]
      have hsum : y i ^ p ≤ x i ^ p + y i ^ p := by
        linarith only [pow_nonneg (hx i hi) p]
      calc
        z i ^ p ≤ (2 * y i) ^ p :=
          pow_le_pow_left₀ (hz i hi) hzy p
        _ = (2 : ℝ) ^ p * y i ^ p := by rw [mul_pow]
        _ ≤ _ := mul_le_mul_of_nonneg_left hsum (pow_nonneg (by norm_num) p)
    · have hzx : z i ≤ 2 * x i := by linarith [htri i hi]
      have hsum : x i ^ p ≤ x i ^ p + y i ^ p := by
        linarith only [pow_nonneg (hy i hi) p]
      calc
        z i ^ p ≤ (2 * x i) ^ p :=
          pow_le_pow_left₀ (hz i hi) hzx p
        _ = (2 : ℝ) ^ p * x i ^ p := by rw [mul_pow]
        _ ≤ _ := mul_le_mul_of_nonneg_left hsum (pow_nonneg (by norm_num) p)
  calc
    (∑ i ∈ I, z i ^ p) ≤
        ∑ i ∈ I, (2 : ℝ) ^ p * (x i ^ p + y i ^ p) :=
      Finset.sum_le_sum hpnt
    _ = _ := by rw [← Finset.mul_sum, Finset.sum_add_distrib]

#print axioms realLinearCombinationCommutator
#print axioms correctedExponentCommutator
#print axioms finiteTrianglePowerCost

end Bgs.NativeNormalFormFiniteKernels
