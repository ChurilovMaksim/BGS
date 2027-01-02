import Std
/-! Scoped algebra gates, not formalization of the uniform Herglotz estimates. -/
theorem cauchy_scaled_density (a z : Rat) (ha : a≠0) (h1 : 1-a≠0) (hd : z*z+((1-a)/a)*((1-a)/a)≠0) :
  ((1-a)/a)/(z*z+((1-a)/a)*((1-a)/a))/a=(1-a)/((a*z)*(a*z)+(1-a)*(1-a)) := by grind
theorem shifted_ratio_even_numerator (x y b c : Rat) :
  (x-y)*(x-y)+b*b-c*c=(x-y)*(x-y)+(b-c)*(b-c)+2*c*(b-c) := by grind
theorem majority_threshold_rebase (a z h : Rat) (ha : a≠0) : ((1-a)*z+a*h)/a=h+(1-a)*z/a := by grind
theorem short_prefix_normalization (N a : Rat) (hn : N≠0) (ha : a≠0) : (1/N)/a=1/(N*a) := by grind
#print axioms cauchy_scaled_density
#print axioms shifted_ratio_even_numerator
#print axioms majority_threshold_rebase
#print axioms short_prefix_normalization
