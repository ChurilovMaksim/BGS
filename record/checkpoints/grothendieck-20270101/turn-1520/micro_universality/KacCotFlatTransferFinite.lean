import Std
/-! Bounded rational finite identities only. No analytic Gram integral,
    stationary law, original native trace transfer or universality formalized. -/

theorem min_tail_three_real (a b c : Rat) :
  a*a + 2*a*b + 2*a*c + 2*b*b + 4*b*c + 3*c*c =
  (a+b+c)^2 + (b+c)^2 + c^2 := by grind

theorem tail_two_gap_identity (x y : Rat) :
  2*(x^2+y^2) - (x-y)^2 = (x+y)^2 := by grind

theorem finite_flat_covariance_example :
  ((1 : Rat) - (1/3)^2)/(6+1) = 8/63 := by grind

theorem finite_effective_perturbation_scaling :
  ((1 : Rat)/100)^2*(100/10)^2=1/100 := by grind

theorem finite_protected_cayley_difference (x y : Rat) (hx:x≠0) (hy:y≠0) :
  (1-1/x)-(1-1/y)=(x-y)/(x*y) := by grind

#print axioms min_tail_three_real
#print axioms tail_two_gap_identity
#print axioms finite_flat_covariance_example
#print axioms finite_effective_perturbation_scaling
#print axioms finite_protected_cayley_difference
