import Std

/-! Finite rational algebra checks for the all-beta Jack transform and radial
absolute-beta estimates. Not a formalization of gamma integrals, Q-operators,
complex roots, analytic limits or spectral universality. -/

theorem neutral_three_cumulative_products (u v w : Rat) :
  u*(u*v)*(u*v*w)*(u*v*w) = (u*u*u*u)*(v*v*v)*(w*w) := by grind

theorem beta2_rising_factor_cross_cancel (s : Rat) :
  (s*(s+1)*(s+2))*(s+3) = s*((s+1)*(s+2)*(s+3)) := by grind

theorem phase_recurrence_two_coefficients (s l g : Rat) :
  (s+1)/4+(l+1/2-g)/2 = (s+2+2*l-2*g)/4 := by grind

theorem radial_primitive_single_cross_multiplication (p s : Rat) :
  (1-s+s*p) + (p-1)*(1-s) = p := by grind

theorem shifted_radius_quadratic_at_max (m n r : Rat) :
  m^2-(1+(m+n-1)*r^2)*m+m*n*r^2 = m*(m-1)*(1-r^2) := by grind

theorem radial_three_direction_determinant (u v : Rat) :
  u*(1-0)-v*(0-1)+(1-u-v)*(1-0) = 1 := by grind

#print axioms neutral_three_cumulative_products
#print axioms beta2_rising_factor_cross_cancel
#print axioms phase_recurrence_two_coefficients
#print axioms radial_primitive_single_cross_multiplication
#print axioms shifted_radius_quadratic_at_max
#print axioms radial_three_direction_determinant
