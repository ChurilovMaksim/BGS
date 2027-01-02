import Mathlib

/-!
Bounded finite algebra only for the zero-twist interpolation comparison.
This file does not formalize asymptotics, quadrature, or Lindemann-Weierstrass.
-/

theorem zero_twist_cyclic_three (z0 z1 z2 a0 a1 a2 : ℂ) :
    (z1-z0)*a0 + (z2-z1)*a1 + (z0-z2)*a2 =
      z0*(a2-a0) + z1*(a0-a1) + z2*(a1-a2) := by
  ring

theorem zero_twist_cyclic_four (z0 z1 z2 z3 a0 a1 a2 a3 : ℚ) :
    (z1-z0)*a0 + (z2-z1)*a1 + (z3-z2)*a2 + (z0-z3)*a3 =
      z0*(a3-a0) + z1*(a0-a1) + z2*(a1-a2) + z3*(a2-a3) := by
  ring

theorem zero_twist_vp_low_coeff (x : ℚ) :
    2*(1-x/2)-(1-x)=1 := by
  ring

theorem zero_twist_vp_edge_coeff :
    (2:ℚ)*(1-(1:ℚ)/2)-0=1 := by
  norm_num

theorem zero_twist_canonical_square_expansion (r a b : ℚ) :
    (r+a)^2+b^2-r^2 = 2*r*a+a^2+b^2 := by
  ring

#print axioms zero_twist_cyclic_three
#print axioms zero_twist_cyclic_four
#print axioms zero_twist_vp_low_coeff
#print axioms zero_twist_vp_edge_coeff
#print axioms zero_twist_canonical_square_expansion
