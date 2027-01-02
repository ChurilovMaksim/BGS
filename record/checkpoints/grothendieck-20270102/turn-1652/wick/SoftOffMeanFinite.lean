import Std
/-! Scalar finite identities of the radial spectral comparison only. -/
theorem signed_coboundary_two (x y : Rat) : x-x/2-(-y/2)=(x+y)/2 := by grind
theorem signed_coboundary_three (x y z : Rat) :
 x-(2*x+y)/3+(2*y+z)/3=(x+y+z)/3 := by grind
theorem pole_center_radial (u m a k : Rat) : u*m*a-u*k=u*(m*a-k) := by grind
#print axioms signed_coboundary_two
#print axioms signed_coboundary_three
#print axioms pole_center_radial
