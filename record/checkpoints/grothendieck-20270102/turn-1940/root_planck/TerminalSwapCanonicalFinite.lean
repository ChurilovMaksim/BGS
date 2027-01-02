import Std.Tactic

theorem swap_relative_quadratic (u s v t : Int) :
 u*s-v*t+u*t-s*v=(u-v)*(s+t) := by grind

theorem stationary_mixed_block (x y : Int) :
 (-y)*(-x)+x*(-y)+y*(-x)= -x*y := by grind

theorem rectangle_opposite_linear_cancel (x y a b : Int) :
 (x-y)*a+(y-x)*a+(x-y)*b+(y-x)*b=0 := by grind

#print axioms swap_relative_quadratic
#print axioms stationary_mixed_block
#print axioms rectangle_opposite_linear_cancel
