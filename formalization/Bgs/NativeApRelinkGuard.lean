import Std

/-! Exact finite gates for the fixed AP triple relinking. No shadowing,
Gibbs, holonomy identification, or asymptotic statement is formalized. -/
namespace Bgs.NativeApRelinkGuard

theorem triangleAndRibbons (u s v t : Int) :
    (u*t-v*s)+u*s+(v-u)*(t-s)+(-v)*(-t)=2*(u*s-v*s+v*t) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  omega

theorem forwardMiddleTranslation (a b d : Int) :
    (a+2*d)-(b+d)=a-b+d := by omega

theorem forwardLastTranslation (a b d m : Int) :
    (a+d)-(b+m-d)=(a-b+2*d)-m := by omega

theorem inverseTranslations (a b d m : Int) :
    ((b+m-d)-(a+d)=b-a-2*d+m) ∧
    ((b+m-d)-(a+d)+d=b-a-d+m) ∧
    ((b+m-d)-(a+d)+2*d=b-a+m) := by omega

theorem canonicalThirdMomentExact :
    (27 : Nat)*8*2*60+9*8*3=363*3*24 := by decide

theorem symmetricLargeBoxLower : (4 : Nat)*1000*32<363*397 := by decide

end Bgs.NativeApRelinkGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeApRelinkGuard.triangleAndRibbons
#print axioms Bgs.NativeApRelinkGuard.forwardMiddleTranslation
#print axioms Bgs.NativeApRelinkGuard.forwardLastTranslation
#print axioms Bgs.NativeApRelinkGuard.inverseTranslations
#print axioms Bgs.NativeApRelinkGuard.canonicalThirdMomentExact
#print axioms Bgs.NativeApRelinkGuard.symmetricLargeBoxLower
