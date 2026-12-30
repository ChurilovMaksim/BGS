import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

/-! Finite algebraic kernels for dimension-rotation secular compactification and
fixed-radius positive/negative moments. No analytic/group/semiclassical limit is
formalized here. -/
namespace Bgs.DimensionSecularRotation
open scoped BigOperators

 theorem splitSigns (x : ℝ) : max x 0 - max (-x) 0 = x ∧
    max x 0 + max (-x) 0 = |x| := by
  by_cases hx : 0 ≤ x
  · rw [max_eq_left hx, max_eq_right (by linarith : -x ≤ 0), abs_of_nonneg hx]
    constructor <;> ring
  · have hn : x ≤ 0 := le_of_lt (lt_of_not_ge hx)
    rw [max_eq_right hn, max_eq_left (by linarith : 0 ≤ -x), abs_of_nonpos hn]
    constructor <;> ring

 theorem equalSignMass {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (hx : ∑ i ∈ s, x i = 0) :
    (∑ i ∈ s, max (x i) 0) = (∑ i ∈ s, max (-x i) 0) ∧
    (∑ i ∈ s, |x i|) = 2 * ∑ i ∈ s, max (x i) 0 := by
  have hd : (∑ i ∈ s, max (x i) 0) - (∑ i ∈ s, max (-x i) 0) = 0 := by
    rw [← Finset.sum_sub_distrib]
    simpa only [fun i => (splitSigns (x i)).1] using hx
  have ha : (∑ i ∈ s, max (x i) 0) + (∑ i ∈ s, max (-x i) 0) =
      ∑ i ∈ s, |x i| := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i hi
    exact (splitSigns (x i)).2
  constructor <;> linarith

 theorem weightedFourierBound {ι : Type*} (s : Finset ι) (x w : ι → ℝ)
    (hw : ∀ i ∈ s, |w i| ≤ 1) : |∑ i ∈ s, x i * w i| ≤ ∑ i ∈ s, |x i| := by
  calc
    |∑ i ∈ s, x i * w i| ≤ ∑ i ∈ s, |x i * w i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, |x i| := by
      apply Finset.sum_le_sum
      intro i hi
      rw [abs_mul]
      simpa using mul_le_mul_of_nonneg_left (hw i hi) (abs_nonneg (x i))

 theorem expClip (q x : ℝ) : Real.exp (q * max x 0) ≤ 1 + Real.exp (q*x) := by
  by_cases hx : 0 ≤ x
  · rw [max_eq_left hx]
    linarith
  · rw [max_eq_right (le_of_lt (lt_of_not_ge hx)), mul_zero, Real.exp_zero]
    linarith [Real.exp_pos (q*x)]

 theorem explicitRadius (t : ℝ) (ht : 0 < t) (hsmall : t < 1 / 38) :
    1 < (1 - 19*t) * (1+38*t) := by
  have h : 0 < t*(19-722*t) := mul_pos ht (by linarith)
  nlinarith

 theorem boxDiffCount (N K C L : ℝ) (hN : 0 < N) (hK : 0 ≤ K)
    (hc : N*N ≤ K*C) (hp : C ≤ N+2*N*L) : N ≤ K*(1+2*L) := by
  have h : N*N ≤ N*(K*(1+2*L)) := calc
    N*N ≤ K*C := hc
    _ ≤ K*(N+2*N*L) := mul_le_mul_of_nonneg_left hp hK
    _ = N*(K*(1+2*L)) := by ring
  exact le_of_mul_le_mul_left h hN

 theorem coefficientMomentBudget (r p H q moment L : ℝ) (hH : 0 < H)
    (hq : 0 ≤ q) (hcoeff : r*p/(2*H) ≤ L) (hs : 2*moment = L) :
    q*r*p/(4*H) ≤ q*moment := by
  have hh : r*p ≤ L*(2*H) := (div_le_iff₀ (show 0 < 2*H by positivity)).mp hcoeff
  have hn : r*p ≤ 4*H*moment := by nlinarith
  apply (div_le_iff₀ (by positivity : 0 < 4*H)).mpr
  have hmul := mul_le_mul_of_nonneg_left hn hq
  convert hmul using 1 <;> ring

/-- Finite dual pole convolution; the identity does not require distinct roots. -/
theorem dualPoleConvolution (L B : ℝ) (n : ℕ) :
    (L-B) * (∑ k ∈ Finset.range (n+1), L^k * B^(n-k)) = L^(n+1)-B^(n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have he : (∑ k ∈ Finset.range (n+1), L^k * B^(n+1-k)) =
        B * (∑ k ∈ Finset.range (n+1), L^k * B^(n-k)) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro k hk
      have hk' : k ≤ n := by
        have hmem := Finset.mem_range.mp hk
        omega
      have h : n+1-k = n-k+1 := by omega
      rw [h, pow_succ]
      ring
    change (L-B) * ((∑ k ∈ Finset.range (n+1), L^k * B^(n+1-k)) + L^(n+1)*B^(n+1-(n+1))) = _
    rw [he, Nat.sub_self, pow_zero, mul_one, mul_add, show (L-B)*(B* (∑ k ∈ Finset.range (n+1), L^k * B^(n-k))) = B*((L-B)*(∑ k ∈ Finset.range (n+1), L^k * B^(n-k))) by ring, ih]
    simp only [pow_succ]
    ring

end Bgs.DimensionSecularRotation

#print axioms Bgs.DimensionSecularRotation.splitSigns
#print axioms Bgs.DimensionSecularRotation.equalSignMass
#print axioms Bgs.DimensionSecularRotation.weightedFourierBound
#print axioms Bgs.DimensionSecularRotation.expClip
#print axioms Bgs.DimensionSecularRotation.explicitRadius
#print axioms Bgs.DimensionSecularRotation.boxDiffCount
#print axioms Bgs.DimensionSecularRotation.coefficientMomentBudget

#print axioms Bgs.DimensionSecularRotation.dualPoleConvolution
