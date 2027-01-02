import Std
/-! Scalar arithmetic gates for exact centered variance and finite Fejer only. -/
theorem center_two (x y : Rat) : (x-(x+y)/2)+(y-(x+y)/2)=0 := by grind
theorem variance_two (x y : Rat) : (x-(x+y)/2)^2+(y-(x+y)/2)^2=(x-y)^2/2 := by grind
theorem fejer_two (r s : Rat) : (2*r+2*s)/4=(r+s)/2 := by grind
#print axioms center_two
#print axioms variance_two
#print axioms fejer_two
