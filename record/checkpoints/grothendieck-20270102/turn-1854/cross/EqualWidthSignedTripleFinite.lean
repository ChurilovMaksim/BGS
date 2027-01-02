import Std.Tactic

theorem signed_duplicate_baseline (a b c d r : Int) :
 a*a*a*b*c+(a*r-a*a*a)*d = a*a*a*(b*c-d)+a*r*d := by grind

theorem opposite_centered_baseline (a b : Int) :
 a*a*a*(-b)*(-b)=a*a*a*b*b := by grind

theorem equal_width_duplicate_scale (a tau : Int) :
 a*(tau*a)*a=tau*a*a*a := by grind

#print axioms signed_duplicate_baseline
#print axioms opposite_centered_baseline
#print axioms equal_width_duplicate_scale
