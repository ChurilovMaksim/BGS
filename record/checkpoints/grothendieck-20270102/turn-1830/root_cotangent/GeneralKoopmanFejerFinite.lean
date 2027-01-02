import Std.Tactic

theorem fejer_two_step_zero_time (a b c d : Int) :
 (a+b+c+d)-(a+b)-(c+d)=0 := by omega

theorem rank_one_two_coordinate_power (x y : Int) :
 (x*x)*(x*x)+(x*y)*(x*y)=(x*x)*(x*x+y*y) := by grind

theorem rank_one_two_coordinate_trace (x y : Int) :
 x*x*x*x+2*x*x*y*y+y*y*y*y=(x*x+y*y)*(x*x+y*y) := by grind

#print axioms fejer_two_step_zero_time
#print axioms rank_one_two_coordinate_power
#print axioms rank_one_two_coordinate_trace
