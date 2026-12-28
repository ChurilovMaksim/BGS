import Std

/-! Exact finite gates, not a proof of the free-timing trace estimates. -/
namespace Bgs.NativeFreeTimeApertureGuard

theorem freeMiddleTranslation (a b k l : Int) :
    (a+k+l)-(b+k) = a-b+l := by omega

theorem freeLastTranslation (a b k l m : Int) :
    (a+k)-(b+m-l) = a-b+k+l-m := by omega

theorem freeInverseMiddle (a b k l : Int) :
    (b+k)-(a+k+l) = b-a-l := by omega

theorem fourthTentMomentCleared :
    (27 : Nat)*1680+9*84+1 = 46117 := by decide

theorem fourthMassDenominatorCleared :
    (3360 : Nat)*1250=4200000 := by decide

theorem smoothBandRates :
    (100:Int)+4-2*64= -24 ∧ 8-49= -41 ∧ 4-100= -96 := by decide

theorem hardBandRates :
    (200:Int)+13-50=163 ∧ 200+9-50=159 ∧ 200+5-50=155 := by decide

theorem logarithmicFactorCleared : (4200000 : Nat)*50=210000000 := by decide

theorem stableCorePhaseCleared : (4 : Nat)*25=100 := by decide

theorem stableCollarConeCleared : (2 : Nat)*8=16 := by decide

end Bgs.NativeFreeTimeApertureGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeFreeTimeApertureGuard.freeMiddleTranslation
#print axioms Bgs.NativeFreeTimeApertureGuard.freeLastTranslation
#print axioms Bgs.NativeFreeTimeApertureGuard.freeInverseMiddle
#print axioms Bgs.NativeFreeTimeApertureGuard.fourthTentMomentCleared
#print axioms Bgs.NativeFreeTimeApertureGuard.fourthMassDenominatorCleared
#print axioms Bgs.NativeFreeTimeApertureGuard.smoothBandRates
#print axioms Bgs.NativeFreeTimeApertureGuard.hardBandRates
#print axioms Bgs.NativeFreeTimeApertureGuard.logarithmicFactorCleared
#print axioms Bgs.NativeFreeTimeApertureGuard.stableCorePhaseCleared
#print axioms Bgs.NativeFreeTimeApertureGuard.stableCollarConeCleared
