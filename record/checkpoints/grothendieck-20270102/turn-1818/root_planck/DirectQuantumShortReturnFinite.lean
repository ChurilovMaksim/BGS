import Std.Tactic

theorem cotangent_left_coordinate (a b c d x y : Int) :
 a*(d*x-c*y)+c*(-b*x+a*y)=(a*d-b*c)*x := by grind

theorem cotangent_right_coordinate (a b c d x y : Int) :
 b*(d*x-c*y)+d*(-b*x+a*y)=(a*d-b*c)*y := by grind

theorem quadratic_congruence (a b c d p q r x y : Int) :
 (a*a*p+2*a*b*q+b*b*r)*x*x
 +2*(a*c*p+(a*d+b*c)*q+b*d*r)*x*y
 +(c*c*p+2*c*d*q+d*d*r)*y*y
 =p*(a*x+c*y)*(a*x+c*y)+2*q*(a*x+c*y)*(b*x+d*y)+r*(b*x+d*y)*(b*x+d*y) := by grind

#print axioms cotangent_left_coordinate
#print axioms cotangent_right_coordinate
#print axioms quadratic_congruence
