import Std.Tactic

-- Clearing the integer duplication denominator preserves each rank-one
-- covariance entry exactly.
theorem fixed_covariance_copy (k a x y : Int) :
  k*(a*a*x*y)=(k*a*a)*x*y := by grind

-- Scalar all-ones direction for a finite two-label probability vector.
theorem coherent_scalar_mass (t p q : Int) (hp : p+q=1) :
  t*p+t*q=t := by grind

#print axioms fixed_covariance_copy
#print axioms coherent_scalar_mass
