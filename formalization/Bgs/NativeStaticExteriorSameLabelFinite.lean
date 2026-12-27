import Std

/-! Finite scalar/algebra constituents of the same-label pair compression.
The classical observation singleton, semiclassical contradiction, and full
native signed asymptotic theorem are not formalized here. -/
namespace Bgs.NativeStaticExteriorSameLabelFinite

/-- Two loss squares add exactly under a pair of orthogonal projections,
using squared losses as abstract nonnegative magnitudes. -/
theorem twoProjectionLoss (n n₁ n₂ l₁ l₂ : Nat) (h₁ : n=n₁+l₁)
    (h₂ : n₁=n₂+l₂) : n=n₂+l₁+l₂ := by omega

/-- A nonzero total loss is forced if the comparison square has positive gap
and the compression errors cannot pay it (integer-cleared inequality). -/
theorem compressionGap (target full err gap : Nat) (h : target≤full+err)
    (hg : full+gap≤target) : gap≤err := by omega

/-- Removing the N equal original generator labels leaves N(N−1) pairs. -/
theorem exteriorDimension (n : Nat) (h : 1≤n) : n*n-n=n*(n-1) := by
  have hn : n-1+1=n := by omega
  calc
   n*n-n = n*(n-1+1)-n := by rw [hn]
   _ = n*(n-1)+n-n := by rw [Nat.mul_add,Nat.mul_one]
   _ = n*(n-1) := by omega

/-- Static signed square difference factors exactly into difference and
sum of the original complex amplitudes (integer analogue). -/
theorem squareCorrection (a b : Int) : a*a-b*b=(a-b)*(a+b) := by
  simp [Int.sub_mul, Int.mul_add, Int.mul_comm a b]
  omega

/-- Repeat count versus strict middle and pair costs classwise. -/
theorem repeatedLePairMiddle (s : Nat) (hs : 1≤s) :
  s-1≤2*((if s=2 then 1 else 0)+(s-2)) := by
  by_cases h : s=2 <;> simp [h] <;> omega

end Bgs.NativeStaticExteriorSameLabelFinite
#print axioms Bgs.NativeStaticExteriorSameLabelFinite.twoProjectionLoss
#print axioms Bgs.NativeStaticExteriorSameLabelFinite.compressionGap
#print axioms Bgs.NativeStaticExteriorSameLabelFinite.exteriorDimension
#print axioms Bgs.NativeStaticExteriorSameLabelFinite.squareCorrection
#print axioms Bgs.NativeStaticExteriorSameLabelFinite.repeatedLePairMiddle
