import Std

/-! Finite constituent arithmetic of varying graph transfers; no classical
semiclassical or full static norm theorem formalization. -/
namespace Bgs.NativeStaticVaryingMicroscopicPermutationFinite

/-- The two changing-graph projection losses telescope exactly. -/
theorem tripleLoss (n n₁ n₂ l₁ l₂ : Nat) (h₁ : n=n₁+l₁)
    (h₂ : n₁=n₂+l₂) : n=n₂+l₁+l₂ := by omega

/-- Intermediate-compression error must pay the gap of the full product. -/
theorem changingCompressionGap (target full err gap : Nat) (h : target≤full+err)
    (hg : full+gap≤target) : gap≤err := by omega

/-- d observations have d−1 internal edges; successive edge pairs use
floor((d−1)/2) gap factors. -/
theorem internalPairs (d : Nat) :
    2*((d-1)/2)≤d-1 ∧ d-1≤2*((d-1)/2)+1 := by omega

/-- Two-row/column independent product corrections retain the same exact
algebraic factorization. -/
theorem productCorrection (a b c d : Int) : a*b-c*d=(a-c)*b+c*(b-d) := by
  simp [Int.sub_mul,Int.mul_sub]
  omega

end Bgs.NativeStaticVaryingMicroscopicPermutationFinite
#print axioms Bgs.NativeStaticVaryingMicroscopicPermutationFinite.tripleLoss
#print axioms Bgs.NativeStaticVaryingMicroscopicPermutationFinite.changingCompressionGap
#print axioms Bgs.NativeStaticVaryingMicroscopicPermutationFinite.internalPairs
#print axioms Bgs.NativeStaticVaryingMicroscopicPermutationFinite.productCorrection
