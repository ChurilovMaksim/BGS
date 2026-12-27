import Lean

/-! Exact finite arithmetic kernels for dyadic occupancy and p=5
interpolation scaling; no formalization of the full analytic transfer. -/
namespace Bgs.NativeRmsCanonicalTransferFinite

theorem badMassStep (k energy q x : Rat)
    (h : k*q*q≤energy) (hx : q*q≤x*x) :
    (k+1)*q*q≤energy+x*x := by grind

theorem dyadicEqualityCleared (M q n e c b5 : Rat)
    (hm : M*q*q=n*e*e) (hb : b5=c*q*q*q*q*q*n) :
    M*M*M*b5*q=c*n*(n*e*e)*(n*e*e)*(n*e*e) := by
  have h3 := congrArg (fun x : Rat => x*x*x) hm
  grind

/-- The arithmetic exponent q^{-1} in the fourth power of the squared
p=5 dyadic occupancy bound, with exact cleared factors. -/
theorem dyadicPowerCleared (n e q c : Rat) :
    ((n*e*e)*(n*e*e)*(n*e*e))*c*n*q*q =
      c*n*n*n*n*e*e*e*e*e*e*q*q := by grind

theorem sourceTargetMass (a b c d : Nat) (h : a+b=c+d) :
    a+b+d=c+d+d := by omega

theorem badGoodBudget (bg bb gg g b : Rat)
    (hbg : bg≤g*b) (hbb : bb≤b*b) (hgg : gg≤g) :
    gg+bg+bb≤g+g*b+b*b := by grind

end Bgs.NativeRmsCanonicalTransferFinite
#print axioms Bgs.NativeRmsCanonicalTransferFinite.badMassStep
#print axioms Bgs.NativeRmsCanonicalTransferFinite.dyadicEqualityCleared
#print axioms Bgs.NativeRmsCanonicalTransferFinite.dyadicPowerCleared
#print axioms Bgs.NativeRmsCanonicalTransferFinite.sourceTargetMass
#print axioms Bgs.NativeRmsCanonicalTransferFinite.badGoodBudget
