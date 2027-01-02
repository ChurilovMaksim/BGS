import Std
/-! Scalar finite algebra gates; not a formalization of graph/FUP/Wiener estimates. -/
theorem first_entry_one (e t : Rat) : (e-t)*e = e*e-t*e := by grind
theorem first_entry_three (e t : Rat) :
 (e-t)*e*e+(e-t)*t*e+(e-t)*t*t = e*e*e-t*t*t := by grind
theorem ratio_leading_cancel (x y r : Rat) : x+y+r-x-y = r := by grind
theorem pair_diff_identity (x y a b : Rat) : (x+a)*(y+b)-x*y = x*b+a*y+a*b := by grind
#print axioms first_entry_one
#print axioms first_entry_three
#print axioms ratio_leading_cancel
#print axioms pair_diff_identity
