import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Finite algebraic interfaces of Schur trace-prefix transfer and full joint
partition condensation. The symmetric-function identities and analytic limits
are outside this formalization. -/
namespace Bgs.SchurCondensation
open scoped BigOperators

/-- The nonnegative coherent-vector distance decomposition after exponentiation. -/
theorem coherentDistanceAlgebra (x y b : ℝ) :
    (x*x+y*y)*b+1-2*x = (x-1)^2+y^2+(x*x+y*y)*(b-1) := by ring

/-- Relative partition normalization from absolute norm control and empty-diagram floor. -/
theorem normalizationRatio (A B δ : ℝ) (hB : 1 ≤ B) (hδ : 0 ≤ δ)
    (h : |A-B| ≤ δ) : |A/B-1| ≤ δ := by
  have hBp : 0 < B := by linarith
  rw [show A/B-1 = (A-B)/B by field_simp, abs_div, abs_of_pos hBp]
  apply (div_le_iff₀ hBp).mpr
  have hd : δ ≤ δ*B := by simpa using mul_le_mul_of_nonneg_left hB hδ
  linarith

/-- Full joint error is bounded by the conditional and degree errors. -/
theorem jointProductTV (a b c d : ℝ) (ha : 0 ≤ a) (hd : 0 ≤ d) :
    |a*b-c*d| ≤ a*|b-d|+d*|a-c| := by
  calc
    |a*b-c*d| = |a*(b-d)+d*(a-c)| := by congr 1 <;> ring
    _ ≤ |a*(b-d)|+|d*(a-c)| := abs_add_le _ _
    _ = _ := by rw [abs_mul, abs_mul, abs_of_nonneg ha, abs_of_nonneg hd]

/-- Finite prefix/tail control of the unnormalized degree measure. -/
theorem weightedDegreeBudget {ι : Type*} [DecidableEq ι] (s low : Finset ι) (w d : ι → ℝ)
    (hsub : low ⊆ s) (M eps : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hlo : ∀ i ∈ low, |d i| ≤ M)
    (hhi : ∀ i ∈ s \ low, |d i| ≤ eps) :
    ∑ i ∈ s, w i*|d i| ≤ M*(∑ i ∈ low,w i)+eps*(∑ i ∈ s\low,w i) := by
  classical
  have hs : (∑ i ∈ s\low,w i*|d i|)+(∑ i ∈ low,w i*|d i|) = ∑ i ∈ s,w i*|d i| :=
    Finset.sum_sdiff hsub
  have h1 : (∑ i ∈ low,w i*|d i|) ≤ M*(∑ i ∈ low,w i) := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    have h := mul_le_mul_of_nonneg_left (hlo i hi) (hw i (hsub hi))
    simpa [mul_comm] using h
  have h2 : (∑ i ∈ s\low,w i*|d i|) ≤ eps*(∑ i ∈ s\low,w i) := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    have h := mul_le_mul_of_nonneg_left (hhi i hi) (hw i (Finset.mem_sdiff.mp hi).1)
    simpa [mul_comm] using h
  linarith

/-- Exact geometric reversal, including the cutoff endpoint. -/
theorem degreeDeficitWeight (x : ℝ) (hx : x ≠ 0) (H n : ℕ) (hn : n ≤ H) :
    x^n = x^H * ((1/x)^(H-n)) := by
  have hh : n+(H-n) = H := by omega
  calc
    x^n = x^n*1 := by ring
    _ = x^n*(x^(H-n)*((1/x)^(H-n))) := by
      rw [one_div, inv_pow, mul_inv_cancel₀ (pow_ne_zero _ hx)]
    _ = x^H*((1/x)^(H-n)) := by rw [← mul_assoc, ← pow_add, hh]

end Bgs.SchurCondensation

#print axioms Bgs.SchurCondensation.coherentDistanceAlgebra
#print axioms Bgs.SchurCondensation.normalizationRatio
#print axioms Bgs.SchurCondensation.jointProductTV
#print axioms Bgs.SchurCondensation.weightedDegreeBudget
#print axioms Bgs.SchurCondensation.degreeDeficitWeight
