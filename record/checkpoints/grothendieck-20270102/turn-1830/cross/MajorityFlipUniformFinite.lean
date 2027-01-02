import Std.Tactic

theorem exact_reduced_mixed_field (f s w a : Int) :
 (1-w)*s*a + (f-w*a) = f+(s-(s+1)*w)*a := by grind

theorem reduced_scale_difference (s w : Int) :
 (s-(s+1)*w)-s*(1-2*w)=(s-1)*w := by grind

theorem reduced_scale_upper (s w : Int) :
 s-(s-(s+1)*w)=(s+1)*w := by grind

theorem poisson_parameter_cross_multiplied (n d : Int) :
 (n-d)*d-(n+d)*d = -2*d*d := by grind

#print axioms exact_reduced_mixed_field
#print axioms reduced_scale_difference
#print axioms reduced_scale_upper
#print axioms poisson_parameter_cross_multiplied
