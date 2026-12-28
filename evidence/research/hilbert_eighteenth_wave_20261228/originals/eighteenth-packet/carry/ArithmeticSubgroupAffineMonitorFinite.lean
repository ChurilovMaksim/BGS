import Std

/-! Finite algebraic kernels for arithmetic subgroup observation and cosets.
The high-carrier Egorov estimates and native log-distance dynamics are
separately proved analytic ingredients, not formalized here. -/
namespace Bgs.ArithmeticSubgroupAffineMonitorFinite

/-- A residue coset of the subgroup contains exactly indices whose
integer representatives differ by h times a free coordinate. -/
theorem cosetDifference (r h x y : Int) : (r+h*x)-(r+h*y)=h*(x-y) := by grind

/-- The projective scalar accumulated around the high-carrier commutator
cancels, regardless of the observation phases. -/
theorem commutatorScalar (a b : Int) : -a+b+a-b=0 := by omega

/-- The Fourier shift after cancelling a carrier does not retain the
carrier in its alternating self-pairing (bilinear-coordinate kernel). -/
theorem carrierCancel (k l a b h : Int) :
    (k+h*a)*(-h*b)-(l+h*b)*(-h*a) = k*(-h*b)-l*(-h*a) := by grind

/-- A centered integer c in the subgroup grid has no nearer nonzero
alias than the endpoint half-width, in a denominator-cleared form. -/
theorem positiveAlias (K c j : Int) (hk : 0<K) (hc : -K≤2*c) (hj : 1≤j) :
    K≤2*(c+K*j) := by
  have t : K≤K*j := by
    have h := Int.mul_le_mul_of_nonneg_left hj (by omega : 0≤K)
    simpa using h
  omega

/-- Scaled rounding error is multiplied by h once; denominators are
cleared to avoid making an analytic asymptotic claim. -/
theorem scaledRounding (h e bound : Rat) (hh : 0≤h) (he : e≤bound) :
    h*e≤h*bound := Rat.mul_le_mul_of_nonneg_left he hh

/-- All of the polynomial rate powers have the claimed sign margins once
the rational exponents lie in the stated admissible interval. -/
theorem cutoffMargins (a b : Rat) (ha : 1/2<a) (ha2 : a<2/3)
    (hb : b<1/2) (hab : a+b<1) : 0<2-3*a ∧ 0<2-2*a-2*b ∧
          0<a-b ∧ 0<a-1/2 ∧ 0<1-a-b := by grind

end Bgs.ArithmeticSubgroupAffineMonitorFinite
#print axioms Bgs.ArithmeticSubgroupAffineMonitorFinite.cosetDifference
#print axioms Bgs.ArithmeticSubgroupAffineMonitorFinite.commutatorScalar
#print axioms Bgs.ArithmeticSubgroupAffineMonitorFinite.carrierCancel
#print axioms Bgs.ArithmeticSubgroupAffineMonitorFinite.positiveAlias
#print axioms Bgs.ArithmeticSubgroupAffineMonitorFinite.scaledRounding
#print axioms Bgs.ArithmeticSubgroupAffineMonitorFinite.cutoffMargins
