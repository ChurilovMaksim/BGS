import Lean

/-! Scoped algebraic checks for the exact bounded determinant-ratio pin.
No native matched/unmatched asymptotic or weak Sine limit is formalized. -/
namespace Bgs.BoundedWardProjectedPositiveRatioPinFinite

theorem radiusFactor (C invC t : Rat) (h : C*invC=1) :
  1+C*C-2*C*t=C*(C+invC-2*t) := by grind

theorem inverseRadiusGapCleared (A C : Rat) :
  A*C*(A-C)+C-A=(C-A)*(1-A*C) := by grind

theorem monotoneRadiusPositive (A C : Rat) (hA : 0<A) (hC : A<C) (h1 : C<1) :
  0<(C-A)*(1-A*C) := by
  have h0 : 0<C := by grind
  have hA1 : A<1 := by grind
  have hmul := Rat.mul_lt_mul_of_pos_right hA1 h0
  have h2 : A*C<1 := by grind
  exact Rat.mul_pos (by grind) (by grind)

theorem exactProjectedFactorCleared (A C : Rat) :
    A*A*(A-C)*(A-C)=(A*A-A*C)*(A*A-A*C) := by grind

theorem completeUpper (total matched unmatched benchmark : Rat) (h : total=matched+unmatched)
    (hm : matched≤benchmark) (hu : unmatched≤0) : total≤benchmark := by grind

end Bgs.BoundedWardProjectedPositiveRatioPinFinite
#print axioms Bgs.BoundedWardProjectedPositiveRatioPinFinite.radiusFactor
#print axioms Bgs.BoundedWardProjectedPositiveRatioPinFinite.inverseRadiusGapCleared
#print axioms Bgs.BoundedWardProjectedPositiveRatioPinFinite.monotoneRadiusPositive
#print axioms Bgs.BoundedWardProjectedPositiveRatioPinFinite.exactProjectedFactorCleared
#print axioms Bgs.BoundedWardProjectedPositiveRatioPinFinite.completeUpper
