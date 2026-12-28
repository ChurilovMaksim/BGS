import Std

/-! Narrow finite arithmetic behind the microscopic permutation gap. The
actual classical delay and uniform quantum norm gap are not formalized. -/
namespace Bgs.NativeStaticMicroscopicPermutationFinite

/-- Relative displacement is the difference of the two original displacements. -/
theorem relativeDisplacement (a b c : Int) : (a-c)=(a-b)-(c-b) := by omega

/-- If two scalar displacements lie within R/2 then their difference lies
within R (integer-cleared signed form). -/
theorem relativeThreshold (a b R : Int) (ha : -R≤2*a ∧ 2*a≤R)
    (hb : -R≤2*b ∧ 2*b≤R) : -R≤a-b ∧ a-b≤R := by omega

/-- The nonnegative product domination of two amplitudes follows from
(a-b)^2≥0 (integer-cleared analogue). -/
theorem graphProductDomination (a b : Int) (h : 0≤(a-b)*(a-b)) : 2*a*b≤a*a+b*b := by
  have he : (a-b)*(a-b)=a*a+b*b-2*a*b := by
    simp [Int.mul_sub,Int.sub_mul,Int.mul_assoc,Int.mul_comm a b]
    omega
  rw [he] at h
  omega

/-- Exact telescope of two projection losses. -/
theorem graphLoss (n n₁ n₂ l₁ l₂ : Nat) (h₁ : n=n₁+l₁)
    (h₂ : n₁=n₂+l₂) : n=n₂+l₁+l₂ := by omega

/-- A positive gap exceeds errors in the opposite-flow test. -/
theorem gapContradiction (low hi gap : Nat) (h : low≤hi) (hg : hi<gap) : low<gap := by omega

/-- The complex-product static correction is a two-term algebraic
perturbation, in its exact integer analogue. -/
theorem productCorrection (a b c d : Int) : a*b-c*d=(a-c)*b+c*(b-d) := by
  simp [Int.sub_mul,Int.mul_sub]
  omega

end Bgs.NativeStaticMicroscopicPermutationFinite
#print axioms Bgs.NativeStaticMicroscopicPermutationFinite.relativeDisplacement
#print axioms Bgs.NativeStaticMicroscopicPermutationFinite.relativeThreshold
#print axioms Bgs.NativeStaticMicroscopicPermutationFinite.graphProductDomination
#print axioms Bgs.NativeStaticMicroscopicPermutationFinite.graphLoss
#print axioms Bgs.NativeStaticMicroscopicPermutationFinite.gapContradiction
#print axioms Bgs.NativeStaticMicroscopicPermutationFinite.productCorrection
