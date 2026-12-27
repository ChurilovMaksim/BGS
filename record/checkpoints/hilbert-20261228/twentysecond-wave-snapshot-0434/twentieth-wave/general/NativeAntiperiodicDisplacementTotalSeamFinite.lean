import Std
/-! Narrow integer fold, anti-torsion and bare pairing algebra kernels. -/
namespace Bgs.NativeAntiperiodicDisplacementTotalSeamFinite

theorem sumRecurrence (u1 u2 v1 v2 n1 n2 a : Int)
    (hu : v1=a*u1+n1) (hv : v2=a*u2+n2) :
    v1+v2=a*(u1+u2)+(n1+n2) := by
  rw [hu,hv,Int.mul_add]; omega

theorem sumSeam (u1 u2 v1 v2 : Int)
    (h1 : v1=u2) (h2 : v2=u1) :
    v1+v2=u1+u2 := by omega

theorem halfFoldPolynomial (a w1 w2 : Int) :
    a*w1+w2-(w1+w2)=(a-1)*w1 := by
  rw [Int.sub_mul]; omega

theorem intersectionTwoTorsion (v transformed modulus q1 q2 : Int)
    (h1 : transformed-v=modulus*q1)
    (h2 : transformed+v=modulus*q2) :
    2*v=modulus*(q2-q1) := by
  rw [Int.mul_sub]; omega

/-- Two invariant directions, plus zero residual, give the pedestal. -/
theorem signedPedestal (symmetric antisymmetric residual : Int)
    (h : symmetric=2+residual) :
    symmetric-antisymmetric-2=residual-antisymmetric := by omega

/-- Primitive correction subtracts both genuine bare baselines. -/
theorem bareWitness (zero half total residual : Int)
    (hz : zero=1) (hh : half=1) (ht : total=1)
    (hr : residual=total-zero-half) :
    residual= -1 := by omega

/-- The nonzero fifth-power 41-adic matrix unit determinant. -/
theorem fifthUnitDet : (82 : Int)*82-58*116= -4 := by decide

end Bgs.NativeAntiperiodicDisplacementTotalSeamFinite
#print axioms Bgs.NativeAntiperiodicDisplacementTotalSeamFinite.sumRecurrence
#print axioms Bgs.NativeAntiperiodicDisplacementTotalSeamFinite.sumSeam
#print axioms Bgs.NativeAntiperiodicDisplacementTotalSeamFinite.halfFoldPolynomial
#print axioms Bgs.NativeAntiperiodicDisplacementTotalSeamFinite.intersectionTwoTorsion
#print axioms Bgs.NativeAntiperiodicDisplacementTotalSeamFinite.signedPedestal
#print axioms Bgs.NativeAntiperiodicDisplacementTotalSeamFinite.bareWitness
#print axioms Bgs.NativeAntiperiodicDisplacementTotalSeamFinite.fifthUnitDet
