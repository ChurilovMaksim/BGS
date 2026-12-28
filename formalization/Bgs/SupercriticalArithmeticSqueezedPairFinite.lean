import Std
/-! Scoped finite ordinary Weyl pair-coordinate and second-carrier algebra.
Not a formalization of plane CV, native semiclassical gap or log-distance drift. -/
namespace Bgs.SupercriticalArithmeticSqueezedPairFinite

/-- Integer-unimodular pairing position transform c=x, d=y−x. -/
theorem pairPosition (x y a b : Int) : (y-b)-(x+a)=(y-x)-a-b := by omega

/-- The doubled ordinary half-phase is exactly preserved under the paired
position-coordinate change, including wrap/parity via integer lifts. -/
theorem ordinaryPairPhase (c d a b ap bp : Int) :
  2*b*c+b*a+2*bp*(c+d)-bp*ap =
  2*(b+bp)*c+(b+bp)*a+2*bp*d+bp*(-a-ap) := by grind

/-- Center and relative Fourier coordinates have the stated transformed shifts. -/
theorem centerRelative (np jp : Int) : -(np-jp)-jp= -np := by omega

/-- Relative Weyl carrier multiplication removes its paired self-pairing. -/
def omega (a b c d : Int) : Int := a*d-b*c

theorem carrierCancel (a b h : Int) : omega a (b+h) 0 (-h)=omega a b 0 (-h) := by unfold omega; grind

/-- Second difference annihilates both affine terms of the local circle lift.
Use twice the local quadratic polynomial to retain integral arithmetic. -/
theorem secondDifference (a b c s : Int) :
  (a+b*(2*s)+c*(2*s)*(2*s))-2*(a+b*s+c*s*s)+a=2*c*s*s := by grind

/-- Literal second derivative stripe retains both nonzero directional pairings. -/
theorem stripePairings : omega (-4) 3 7 (-5) = -1 ∧ omega 0 1 7 (-5) = -7 := by decide

/-- A bad lower-cap discrepancy requires actual label or reference offset. -/
theorem relativeCap (radius noise actual cutoff : Nat)
    (h : actual≤radius+noise) (hh : radius+noise≤cutoff) : actual≤cutoff := by omega

end Bgs.SupercriticalArithmeticSqueezedPairFinite
#print axioms Bgs.SupercriticalArithmeticSqueezedPairFinite.pairPosition
#print axioms Bgs.SupercriticalArithmeticSqueezedPairFinite.ordinaryPairPhase
#print axioms Bgs.SupercriticalArithmeticSqueezedPairFinite.centerRelative
#print axioms Bgs.SupercriticalArithmeticSqueezedPairFinite.carrierCancel
#print axioms Bgs.SupercriticalArithmeticSqueezedPairFinite.secondDifference
#print axioms Bgs.SupercriticalArithmeticSqueezedPairFinite.stripePairings
#print axioms Bgs.SupercriticalArithmeticSqueezedPairFinite.relativeCap
