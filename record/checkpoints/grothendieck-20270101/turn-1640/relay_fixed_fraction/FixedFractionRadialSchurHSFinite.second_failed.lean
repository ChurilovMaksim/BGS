import Std
/-! Bounded algebraic constituents only, not continuous Schur, FIO, physical transfer or BGS proof. -/

theorem half_density_square_identity (a b : Rat) :
    ((a+b)/2)*((a+b)/2)-a*b = ((a-b)*(a-b))/4 := by grind

theorem two_disjoint_two_edge_paths (d a b c e : Rat)
    (h1 : d ≤ a+b) (h2 : d ≤ c+e) :
    (d/2 ≤ a ∨ d/2 ≤ b) ∧ (d/2 ≤ c ∨ d/2 ≤ e) := by grind

theorem true_Gram_difference_scalar (a b : Rat) :
    a*a-b*b=(a-b)*a+b*(a-b) := by grind

theorem fixed_fraction_entropy_margin :
    (1 : Rat) > 1/2 ∧ 1-(1+1/2) < 0 := by grind

theorem smoothing_exponent_margins :
    (3/2 : Rat)-2*(7/8) < -(1/5) ∧
    (1/2 : Rat)-(7/8) < -(1/5) ∧
    1-40*(1-(7/8)-(1/16)) < -(1/5) := by grind

theorem nonempty_Beta_constant_and_Euler_zero (r0 : Rat) (h : r0=1) :
    r0-1=0 ∧ 0*r0=0 ∧ 0*0*r0=0 := by grind

theorem path_two_end_scalar_bound (a b s t : Rat)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (h1 : a ≤ s) (h2 : b ≤ t) : a*b ≤ s*t := by
  exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_right h1 hb)
    (Rat.mul_le_mul_of_nonneg_left h2 hs)

#print axioms half_density_square_identity
#print axioms two_disjoint_two_edge_paths
#print axioms true_Gram_difference_scalar
#print axioms fixed_fraction_entropy_margin
#print axioms smoothing_exponent_margins
#print axioms nonempty_Beta_constant_and_Euler_zero
#print axioms path_two_end_scalar_bound
