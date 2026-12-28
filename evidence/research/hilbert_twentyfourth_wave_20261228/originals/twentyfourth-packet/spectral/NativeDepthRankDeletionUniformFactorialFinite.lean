import Lean

/-! Constituent rank/exponent/counting arithmetic for the uniform factorial
Cayley window. The matrix rank theorem, harmonic sum and spectral limit are
proved analytically, not fully Lean-formalized here. -/
namespace Bgs.NativeDepthRankDeletionUniformFactorialFinite

theorem nearRankBudget (r n : Nat) (h : r≤8*(n+1)) : 2*r≤16*(n+1) := by omega

theorem lowDepthExponent (n r : Rat) :
    2*r+(2/3)*(n-2*r)=(2/3)*n+(2/3)*r := by grind

theorem highDepthExponent (n r : Rat) (h : 2*r≥n) : 2*r≥(2/3)*n ∨ n<0 := by grind

theorem unifiedExponent (k : Rat) : 2*k*(1/3)+(1/3)=1+(2/3)*(k-1) := by grind

theorem allFixedMargin (k : Rat) : 1+(2/3)*(k-1)>2*k*(1/3) := by grind

theorem correctionRatioThreshold (x : Rat) (h : x≤5/12) : 6*x-3≤ -(1/2) := by grind

-- Elementary nonnegative max/mean square identity for two counts.
theorem maxMeanTwo (a b M : Nat) (ha : a≤M) (hb : b≤M) :
    a*a+b*b≤M*(a+b) := by
  have h1 := Nat.mul_le_mul_right a ha
  have h2 := Nat.mul_le_mul_right b hb
  grind

end Bgs.NativeDepthRankDeletionUniformFactorialFinite
#print axioms Bgs.NativeDepthRankDeletionUniformFactorialFinite.nearRankBudget
#print axioms Bgs.NativeDepthRankDeletionUniformFactorialFinite.lowDepthExponent
#print axioms Bgs.NativeDepthRankDeletionUniformFactorialFinite.highDepthExponent
#print axioms Bgs.NativeDepthRankDeletionUniformFactorialFinite.unifiedExponent
#print axioms Bgs.NativeDepthRankDeletionUniformFactorialFinite.allFixedMargin
#print axioms Bgs.NativeDepthRankDeletionUniformFactorialFinite.correctionRatioThreshold
#print axioms Bgs.NativeDepthRankDeletionUniformFactorialFinite.maxMeanTwo
