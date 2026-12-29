import Lean

/-! Finite algebra in the one-point response: symplectic twist composition,
fixed Hessian, period-two gradient assignment and exact isolated-point sum.
No FIO or asymptotic trace formula is asserted in Lean. -/
namespace Bgs.NativePeriodicOrbitTomographyFinite

structure M2 where
 a : Rat
 b : Rat
 c : Rat
 d : Rat

def tx (A:M2) (x y:Rat) := A.a*x+A.c*y
def ty (A:M2) (x y:Rat) := A.b*x+A.d*y
def w (x y a b:Rat) := x*b-y*a

theorem oppositeEdgeVanishes (B:M2) (x y t:Rat) :
  w (t*tx B x y) (t*ty B x y) (tx B x y) (ty B x y) = 0 := by simp [w]; grind

theorem selectedEdge (A B:M2) (x y t:Rat) :
  w x y (tx A (t*tx B x y) (t*ty B x y)) (ty A (t*tx B x y) (t*ty B x y)) =
  t*w x y (tx A (tx B x y) (ty B x y)) (ty A (tx B x y) (ty B x y)) := by
  simp [w,tx,ty]; grind

theorem onePeriodEigenbasis (x y r s:Rat) : w x y (r*x) (s*y)=(s-r)*x*y := by simp [w]; grind

theorem twoDimensionalReturnDet (A:M2) (h:A.a*A.d-A.b*A.c=1) :
  (1-A.a)*(1-A.d)-A.b*A.c=2-A.a-A.d := by grind

theorem compositionTwist (a b c d h : Rat) (h1:h*b*d=c*d+a*b) :
  b*d*h=a*b+c*d := by grind

theorem isolatedResponseNormalization (m c r e:Rat) : m*(c*r+e)-m*c*r=m*e := by grind

theorem negativeJacobianFactor (h t:Rat) (hh:h<0) (ht:0<t) : h*t<0 := by exact (Rat.mul_neg_iff_of_pos_right ht).mpr hh

#print axioms oppositeEdgeVanishes
#print axioms selectedEdge
#print axioms onePeriodEigenbasis
#print axioms twoDimensionalReturnDet
#print axioms compositionTwist
#print axioms isolatedResponseNormalization
#print axioms negativeJacobianFactor
end Bgs.NativePeriodicOrbitTomographyFinite
