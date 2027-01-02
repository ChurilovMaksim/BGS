import Std
/-! Scalar arithmetic gates for the layercake comparison and outer defect cap. -/
theorem square_error_split (x y : Rat) (h : 0 ≤ (x-2*y)*(x-2*y)) : x*x ≤ 2*y*y+2*(x-y)*(x-y) := by grind
theorem layercake_two (a b : Rat) : 2*a+(b-a)=a+b := by grind
theorem cap_negative_part (x e : Rat) (h : -e≤x) (he : 0≤e) : max (-x) 0≤e := by grind
#print axioms square_error_split
#print axioms layercake_two
#print axioms cap_negative_part
