import Std
/-! Exact bounded algebra for full-triangle phase caps. No analytic or native geometry formalized. -/
theorem full_value_row (z y : Rat) :
    z - z*y - z*y + z*y*y = z*(1-y)*(1-y) := by grind

theorem terminal_partial_row (z y : Rat) :
    z*(1-y)*(1-y)-z*y*y+z*y*y = z*(1-y)*(1-y) := by grind

theorem reflected_degree_reindex (N L g n nd delta : Int)
    (hLg : L+g=N) (hnd : n+nd+delta=g) :
    2*N-L-2*n-delta = L+2*nd+delta := by omega

theorem reflected_clock_reindex (p s n nd g delta : Int)
    (hnd : n+nd+delta=g) (hs : n+1≤s) :
    p+s+g-2*n-delta ≥ p+nd+1 := by omega

theorem duration_shell_unique_one (d e c z : Nat)
    (hc : 0 < c) (hd : c*d=z) (he : c*e=z) : d=e := by
  apply Nat.eq_of_mul_eq_mul_left hc
  exact hd.trans he.symm

theorem reanchor_pure_separated_phase_three (a b c u v w : Rat) :
    (a+u)-(c+u)+(b+v)-(a+v)+(c+w)-(b+w)=0 := by grind

theorem cyclic_endpoint_jacobian_three (a b c u v w : Rat) :
    (a*u)*(c*u)*(b*v)*(a*v)*(c*w)*(b*w)
       = (a*u)*(a*u)*(b*v)*(b*v)*(c*w)*(c*w) := by grind

theorem large_small_cycle_power (q : Nat) (hq : 3≤q) :
    2*166+(q-3)*101 > 100*q := by omega

theorem long_cycle_power (q : Int) (hq : 402≤q) :
    400-2*(q-1) ≤ -q := by omega

#print axioms full_value_row
#print axioms terminal_partial_row
#print axioms reflected_degree_reindex
#print axioms reflected_clock_reindex
#print axioms duration_shell_unique_one
#print axioms reanchor_pure_separated_phase_three
#print axioms cyclic_endpoint_jacobian_three
#print axioms large_small_cycle_power
#print axioms long_cycle_power
