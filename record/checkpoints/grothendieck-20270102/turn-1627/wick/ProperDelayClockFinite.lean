import Std
/-! Bounded exact scalar arithmetic for the single-cycle comparator.
This does not formalize spectral or Wasserstein convergence. -/
theorem sum_gap_rounding3 (N r n1 n2 n3 : Int)
 (h : N = r+n1+n2+n3) (hr : r = 3) : N = (n1+1)+(n2+1)+(n3+1) := by grind
theorem mean_speed_three (x y z : Rat) : x/3+y/3+z/3=(x+y+z)/3 := by grind
theorem cycle_three_scalar (x y z : Rat) : x*y*z=y*z*x ∧ y*z*x=z*x*y := by grind
theorem cycle_trace_weight (x y z : Rat) : x+y+z=z+x+y := by grind
#print axioms sum_gap_rounding3
#print axioms mean_speed_three
#print axioms cycle_three_scalar
#print axioms cycle_trace_weight
