import Std

/-! Bounded rational algebra for central/general phase mark renewal and
Schur Fourier coefficients. Not a formalization of ergodicity, field limits,
phase continuum, weak semigroups or actual native estimates. -/

theorem geometric_phase_first_coefficient (a abar b : Rat) :
  (1+a*abar)*b-a-abar*b*b=(b-a)*(1-abar*b) := by grind

theorem open_ratio_cross_difference (u z rho t : Rat) :
  u*(1-2*z*rho*t+z*z*rho*rho)-z*(1-2*u*rho*t+u*u*rho*rho)
  =(u-z)*(1-u*z*rho*rho) := by grind

theorem scalar_central_density_pin_eq (l g : Rat) (hpos : l>0)
    (h : l*(l*l+g*g)=l) : l*l+g*g=1 := by
  have hn : l ≠ 0 := by grind
  have h2 : l*(l*l+g*g-1)=0 := by grind
  grind

theorem first_mean_cauchy_integrand_scaling (l g c s : Rat) :
  (c-g*s)^2+(l*s)^2 = c*c-2*c*g*s+s*s*(g*g+l*l) := by grind

theorem regularized_numerator_one (a b : Rat) :
  (1+a*b)-1=a*b := by grind

theorem finite_mixture_two_step_average (p q : Rat) :
  (p+q)/2=(q+p)/2 := by grind

#print axioms geometric_phase_first_coefficient
#print axioms open_ratio_cross_difference
#print axioms scalar_central_density_pin_eq
#print axioms first_mean_cauchy_integrand_scaling
#print axioms regularized_numerator_one
#print axioms finite_mixture_two_step_average
