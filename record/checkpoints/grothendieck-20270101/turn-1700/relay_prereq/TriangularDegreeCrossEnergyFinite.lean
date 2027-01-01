import Std
/-! Scoped finite algebra for bivariate post-projection degree tests. No analytic or physical phase-cap proof. -/

theorem mixed_grid_increment (a b c d : Rat) :
    a*c-b*c-a*d+b*d=(b-a)*(d-c) := by grind

theorem shared_increment_telescopes (a b c d e : Rat) :
    (b-a)*(d-c)+(e-b)*(d-c)=(e-a)*(d-c) := by grind

theorem individual_swapped_reindex
    (N A B g n nd a b : Int) (hg : g=N-A-B) (hn : nd=g-n-a-b) :
    N-B-n-b=A+nd+a ∧ N-A-n-a=B+nd+b := by omega

theorem common_increment_forces_degree_difference (A B n i j : Int)
    (hi : A+n=i) (hj : B+n=j) : A-B=i-j := by omega

theorem signed_duration_unique (c d e z : Int) (hc : c=1 ∨ c = -1)
    (hd : c*d=z) (he : c*e=z) : d=e := by
  rcases hc with h | h <;> subst c <;> omega

theorem signed_difference_nonzero_factor (a b : Int) (h : a+b ≠ 0) :
    a ≠ 0 ∨ b ≠ 0 := by omega

theorem spectator_difference_required_when_core_equal (a b u v i j : Int)
    (hab : a=b) (h : a+u-(b+v)=i-j) : u-v=i-j := by omega

theorem threshold_incidence_unique (A n n' i : Int)
    (h : A+n=i) (h' : A+n'=i) : n=n' := by omega

#print axioms mixed_grid_increment
#print axioms shared_increment_telescopes
#print axioms individual_swapped_reindex
#print axioms common_increment_forces_degree_difference
#print axioms signed_duration_unique
#print axioms signed_difference_nonzero_factor
#print axioms spectator_difference_required_when_core_equal
#print axioms threshold_incidence_unique
