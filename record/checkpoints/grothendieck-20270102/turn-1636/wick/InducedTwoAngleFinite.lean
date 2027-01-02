import Std
/-! Scalar finite polarization checks only. -/
theorem finite_two_cross (x y u v : Rat) : (x+y)*(u+v)-(x*u+y*v)=x*v+y*u := by grind
theorem finite_power_telescope_three (x y : Rat) : x*x*x-y*y*y=(x-y)*(x*x+x*y+y*y) := by grind
#print axioms finite_two_cross
#print axioms finite_power_telescope_three
