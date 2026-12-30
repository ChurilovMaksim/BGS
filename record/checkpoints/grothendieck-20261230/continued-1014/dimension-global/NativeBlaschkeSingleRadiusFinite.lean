import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Finite algebraic kernels for the single-radius fractional Blaschke Fourier
criterion and its Schur shape consequences. No analytic weak limit, kernel
inversion or determinantal asymptotic is formalized. -/
namespace Bgs.BlaschkeSingleRadius
open scoped BigOperators

 theorem windingRounding {ι : Type*} (s : Finset ι) (k : ι → ℤ) (N : ℝ) (hN : N ≠ 0) :
  (∑ i ∈ s, (k i : ℝ)/N)*N = ∑ i ∈ s, (k i : ℝ) := by
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i hi
  field_simp

 theorem meanDefectSplit (x M : ℝ) : min x M + max (x-M) 0 = x := by
  by_cases h : x ≤ M
  · rw [min_eq_left h,max_eq_right (by linarith : x-M≤0)]
    ring
  · have hh : M ≤ x := le_of_lt (lt_of_not_ge h)
    rw [min_eq_right hh,max_eq_left (by linarith : 0≤x-M)]
    ring

 theorem weightedMeanDefect {ι : Type*} (s : Finset ι) (w y : ι → ℝ) (M : ℝ) :
    ∑ i ∈ s, w i*max (y i-M) 0 = (∑ i ∈ s, w i*y i) - (∑ i ∈ s, w i*min (y i) M) := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  have h := congrArg (fun z : ℝ => w i*z) (meanDefectSplit (y i) M)
  rw [mul_add] at h
  linarith

 theorem centeredSecondMoment {ι : Type*} (s : Finset ι) (w k : ι → ℝ) (N : ℝ)
    (hm : ∑ i ∈ s, w i = 1) (hk : ∑ i ∈ s, w i*k i = N) :
    ∑ i ∈ s, w i*(k i-N)^2 = (∑ i ∈ s, w i*(k i)^2)-N^2 := by
  have h : ∑ i ∈ s, w i*(k i-N)^2 =
      (∑ i ∈ s, w i*(k i)^2) - 2*N*(∑ i ∈ s, w i*k i) + N^2*(∑ i ∈ s, w i) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i hi
    ring
  rw [h,hm,hk]
  ring

 theorem pairVarianceAlgebra (x y w : ℝ) : (1/2:ℝ)*(x-y)^2*w =
      (1/2:ℝ)*(x*x+y*y)*w-x*y*w := by ring

 theorem pairVarianceBound (x y w : ℝ) (hw : 0 ≤ w) :
    (1/2:ℝ)*(x-y)^2*w ≤ (x*x+y*y)*w := by
  apply mul_le_mul_of_nonneg_right _ hw
  nlinarith [sq_nonneg (x+y)]

 theorem finiteSurvivalCount (k J : ℕ) :
    ((Finset.range J).filter (fun j => j<k)).card = min J k := by
  have h : (Finset.range J).filter (fun j => j<k) = Finset.range (min J k) := by
    ext x; simp
  rw [h,Finset.card_range]

 theorem upperTailMass (x M : ℝ) (hM : 0 < M) (hx : M ≤ x) :
    1 ≤ x/M := by exact (le_div_iff₀ hM).mpr (by simpa using hx)

end Bgs.BlaschkeSingleRadius

#print axioms Bgs.BlaschkeSingleRadius.windingRounding
#print axioms Bgs.BlaschkeSingleRadius.meanDefectSplit
#print axioms Bgs.BlaschkeSingleRadius.weightedMeanDefect
#print axioms Bgs.BlaschkeSingleRadius.centeredSecondMoment
#print axioms Bgs.BlaschkeSingleRadius.pairVarianceAlgebra
#print axioms Bgs.BlaschkeSingleRadius.pairVarianceBound
#print axioms Bgs.BlaschkeSingleRadius.finiteSurvivalCount
#print axioms Bgs.BlaschkeSingleRadius.upperTailMass
