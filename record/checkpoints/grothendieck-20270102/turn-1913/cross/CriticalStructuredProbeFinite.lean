import Std.Tactic

theorem projection_removal_expansion (b q : Int) :
 (1-q)*b*(1-q)-b = -q*b-b*q+q*b*q := by grind

theorem trace_mean_difference (b p a c : Int) :
 b-a*c*p=b-(a*c)*p := by grind

theorem dyadic_variance_scale (n r a : Int) :
 (n*n)*(a*a*r)=(n*a)*(n*a)*r := by grind

theorem quantile_mixed_scale (a s w : Int) :
 (1-w)*s*a-w*a=(s-(s+1)*w)*a := by grind

#print axioms projection_removal_expansion
#print axioms trace_mean_difference
#print axioms dyadic_variance_scale
#print axioms quantile_mixed_scale
