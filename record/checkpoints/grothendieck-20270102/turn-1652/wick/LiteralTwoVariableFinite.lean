import Std
/-! Scalar covariance and centered variance algebra only. -/
theorem conditional_bernoulli_variance (m s : Rat) : (m-s)+(s-m*m)=m*(1-m) := by grind
theorem difference_quadratic (s t b v : Rat) :
 (s*s+t*t)*b+(s-t)*(s-t)*v=s*s*(b+v)+t*t*(b+v)-2*s*t*v := by grind
theorem complex_diagonal_prob_mass (g : Rat) : (1-g)*(1-g)+2*g*(1-g)+g*g=1 := by grind
#print axioms conditional_bernoulli_variance
#print axioms difference_quadratic
#print axioms complex_diagonal_prob_mass
