import Std

/-! Bounded rational algebra for the cyclic-Jacobi gap representation.
    These checks do not formalize Cauchy determinants, conditional densities,
    complex Fourier inversion or Sine convergence. -/

theorem simplex_two_coordinate_mass_det (s t w : Rat) :
    s * (t * (1-w)) - (t*w) * (-s) = s*t := by grind

theorem scalar_jacobi_cos_cancel (a b s c : Rat) (h : a = b*s*c) :
    a = (b*s)*c := by exact h

theorem rank_one_det_lemma_2 (a b c d u v x y : Rat) :
  (a+u*x)*(d+v*y)-(b+u*y)*(c+v*x)
  = a*d-b*c + (d*u-b*v)*x + (a*v-c*u)*y := by grind

theorem step_minus_linear_difference (a b m d : Rat) (h : b-a=d) :
    (b-m)-(a-m) = d := by grind

theorem cyclic_integral_three_gaps (a b c : Rat) :
  (1-a) + (-b) + (-c) = 1-(a+b+c) := by grind

theorem two_gap_cardinal_total (a b : Rat) (h : a+b=1) :
  (1-a)+(-b)=0 := by grind

#print axioms simplex_two_coordinate_mass_det
#print axioms scalar_jacobi_cos_cancel
#print axioms rank_one_det_lemma_2
#print axioms step_minus_linear_difference
#print axioms cyclic_integral_three_gaps
#print axioms two_gap_cardinal_total
