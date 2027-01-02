import Std
-- Integer lifts of the raw ordinary Weyl midpoint numerator.
theorem midpointCocycle (a b c d j : Int) :
  b*(2*j+a)+d*(2*(j+a)+c)-(b+d)*(2*j+a+c)=a*d-b*c := by grind
-- The stable normal ordering differs from reverse adjoint by the chirp sign.
theorem stableOrder (a b c d : Int) : -(a*d+b*c)+(a*d-b*c) = -2*b*c := by grind
theorem reverseOrder (a b c d : Int) : -(a*d+b*c)-(a*d-b*c) = -2*a*d := by grind
-- Finite Gauss shear after substituting d=2b on integer lifts.
theorem shearFiber (a b c d : Int) (h : d=2*b) : -2*a*b+a*d-b*c = -b*c := by grind
#print axioms midpointCocycle
#print axioms stableOrder
#print axioms reverseOrder
#print axioms shearFiber
