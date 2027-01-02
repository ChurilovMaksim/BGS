import Std.Tactic

theorem size_biased_root_two (t p : Int) :
 (p*t)*t=p*t*t := by grind

theorem cyclic_root_endpoint_four (t x y z : Int) :
 (t*t)*(x*y*z)=t*(t*x*y*z) := by grind

theorem order_four_alternating_weight (r t x y : Int) :
 (r*t)*(x*y)*(r*t)*(y*x)=r*r*t*t*x*x*y*y := by grind

#print axioms size_biased_root_two
#print axioms cyclic_root_endpoint_four
#print axioms order_four_alternating_weight
