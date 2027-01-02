import Std

/-! Bounded rational finite identities corresponding to the interpolation proof.
The analytic and transcendence arguments are outside this module. -/

theorem zero_twist_cyclic_three_std (z0 z1 z2 a0 a1 a2 : Rat) :
    (z1-z0)*a0 + (z2-z1)*a1 + (z0-z2)*a2 =
      z0*(a2-a0) + z1*(a0-a1) + z2*(a1-a2) := by
  grind

theorem zero_twist_cyclic_four_std (z0 z1 z2 z3 a0 a1 a2 a3 : Rat) :
    (z1-z0)*a0 + (z2-z1)*a1 + (z3-z2)*a2 + (z0-z3)*a3 =
      z0*(a3-a0) + z1*(a0-a1) + z2*(a1-a2) + z3*(a2-a3) := by
  grind

theorem zero_twist_vp_low_coeff_std (x : Rat) :
    2*(1-x/2)-(1-x)=1 := by
  grind

theorem zero_twist_vp_edge_coeff_std :
    (2:Rat)*(1-(1:Rat)/2)-0=1 := by
  grind

theorem zero_twist_canonical_square_expansion_std (r a b : Rat) :
    (r+a)^2+b^2-r^2 = 2*r*a+a^2+b^2 := by
  grind

#print axioms zero_twist_cyclic_three_std
#print axioms zero_twist_cyclic_four_std
#print axioms zero_twist_vp_low_coeff_std
#print axioms zero_twist_vp_edge_coeff_std
#print axioms zero_twist_canonical_square_expansion_std
