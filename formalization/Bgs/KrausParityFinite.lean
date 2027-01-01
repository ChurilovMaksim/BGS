import Lean

/-! Exact bounded rational identities used in the Weyl coset, parity run,
   and sharp dephasing algebra. This module does not claim analytic
   transversality, operator norms, limits, or the native Half theorem. -/
namespace Bgs.KrausParityFinite

theorem doubledWeylCrossPhase (dx dy gx gy rx ry : Rat) :
    (dx+gx)*ry-(dy+gy)*rx +
    (dx+gx+rx)*(-dy)-(dy+gy+ry)*(-dx) =
    gx*ry-gy*rx + (-(2*rx+gx))*dy - (-(2*ry+gy))*dx := by grind

theorem scalarSingleton (x y : Rat) (h : x = y) :
    1+x-y=1 := by grind

theorem cosetCollision (a b c d : Rat) :
    (a+b)^2+(c+d)^2 = a*a+b*b+c*c+d*d+2*a*b+2*c*d := by grind

theorem gramSquare (a b : Rat) :
    (a+b)^2-a^2-b^2=2*a*b := by grind

theorem normalizedCross (a b : Rat) :
    (a+b)^2-(a-b)^2=4*a*b := by grind

theorem exactDisplacementRectangle :
    ((1/20 : Rat)^2-(1/200 : Rat)^2)/400=99/16000000 := by grind

theorem switchFilterPointwise (a b : Rat) :
    ((1+a)/2)*((1+b)/2)=(1+a+b+a*b)/4 := by grind

theorem recurrenceQuadraticInvariant (x y : Rat) :
    (3*x+2*y)^2-(4*x+3*y)^2/2=x^2-y^2/2 := by grind

theorem antisymmetricTwoRoot (x y : Rat) :
    (x+y)^2-(x-y)^2=4*x*y := by grind

#print axioms doubledWeylCrossPhase
#print axioms scalarSingleton
#print axioms cosetCollision
#print axioms gramSquare
#print axioms normalizedCross
#print axioms exactDisplacementRectangle
#print axioms switchFilterPointwise
#print axioms recurrenceQuadraticInvariant
#print axioms antisymmetricTwoRoot
end Bgs.KrausParityFinite
