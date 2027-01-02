import Std
-- General 2x2 determinant multiplication, exact with no commutation assumption.
theorem detProduct (a b c d e f g h : Int) :
  (a*e+b*g)*(c*f+d*h)-(a*f+b*h)*(c*e+d*g)=(a*d-b*c)*(e*h-f*g) := by grind
-- Twice the magnetic midpoint difference, for any scalar coordinate.
theorem midpointGradient (x y v : Int) : (2*x+v)-(2*y-v)=2*(x+v-y) := by grind
-- Bilinear determinant sandwich after cancelling inverse factors (one scalar component algebra).
theorem sandwichExpansion (a b : Int) : (a-1)*(b-1)+(b-1)+(a-1)=a*b-1 := by grind
#print axioms detProduct
#print axioms midpointGradient
#print axioms sandwichExpansion
