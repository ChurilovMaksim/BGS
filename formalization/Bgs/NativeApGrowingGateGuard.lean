import Std

/-! Exact finite gates for the growing AP aperture. No oscillatory
integral, physical shadow, Gibbs transfer, or form-factor statement
is formalized here. U,V,D are doubled horizontal coordinates. -/
namespace Bgs.NativeApGrowingGateGuard

theorem gatesDisjoint (U V D R : Int)
    (hu : 2*R ≤ U) (hd : D < R) (hv : V < R) (hs : D+V=U) :
    False := by omega

theorem dGateDenominator (U V D R : Int)
    (hu : 2*R ≤ U) (hd : D<R) (hs : D+V=U) :
    R<V := by omega

theorem vGateDenominator (U V D R : Int)
    (hu : 2*R ≤ U) (hv : V<R) (hs : D+V=U) :
    R<D := by omega

theorem coneExpansionMargin : (2001 : Nat) < 5*999 := by decide

theorem squaredContractionMargins : (6 : Nat) < 25 ∧ (6 : Nat) < 25^2 :=
  by decide

theorem clearedTransferPowers :
    (13 : Int)-50 = -37 ∧ (9 : Int)-50 = -41 := by decide

theorem logCoefficientNumerator : (2 : Nat)*363=726 := by decide

end Bgs.NativeApGrowingGateGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeApGrowingGateGuard.gatesDisjoint
#print axioms Bgs.NativeApGrowingGateGuard.dGateDenominator
#print axioms Bgs.NativeApGrowingGateGuard.vGateDenominator
#print axioms Bgs.NativeApGrowingGateGuard.coneExpansionMargin
#print axioms Bgs.NativeApGrowingGateGuard.squaredContractionMargins
#print axioms Bgs.NativeApGrowingGateGuard.clearedTransferPowers
#print axioms Bgs.NativeApGrowingGateGuard.logCoefficientNumerator
