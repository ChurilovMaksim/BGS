import Lean

/-! Scoped finite algebra for the common-radius positive ratio approximation
and the matched/unmatched error combination. No analytic approximations or
native signed cancellation are formalized. -/
namespace Bgs.MarkedWardFixedRatioUnmatchedFinite

theorem totalCombo (T M U : Rat) (h : T=M+U) : T-M=U := by grind

theorem twoAccuracy (W T M U eps : Rat) (h : T=M+U)
    (h1 : W-T≤eps) (h2 : M≤eps) : W-U≤2*eps := by grind

theorem reverseAccuracy (W T M U eps : Rat) (h : T=M+U)
    (h1 : T-W≤eps) (h2 : -eps≤M) : U-W≤2*eps := by grind

theorem integerExponentialMarkDecomposition (q a b c : Rat) :
  q*a+q*b+q*c=q*(a+b+c) := by grind

theorem secondDifference (a b c : Rat) :
 (c-b)-(b-a)=c-2*b+a := by grind

theorem mixedDifference (a b c d : Rat) : (d-c)-(b-a)=a-b-c+d := by grind

end Bgs.MarkedWardFixedRatioUnmatchedFinite
#print axioms Bgs.MarkedWardFixedRatioUnmatchedFinite.totalCombo
#print axioms Bgs.MarkedWardFixedRatioUnmatchedFinite.twoAccuracy
#print axioms Bgs.MarkedWardFixedRatioUnmatchedFinite.reverseAccuracy
#print axioms Bgs.MarkedWardFixedRatioUnmatchedFinite.integerExponentialMarkDecomposition
#print axioms Bgs.MarkedWardFixedRatioUnmatchedFinite.secondDifference
#print axioms Bgs.MarkedWardFixedRatioUnmatchedFinite.mixedDifference
