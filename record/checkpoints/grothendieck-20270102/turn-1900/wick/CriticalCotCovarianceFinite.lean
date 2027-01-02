import Std
/-! Exact scalar reductions only, not a proof of native covariance/Egorov. -/
theorem conditional_shift_triangle (x y r s : Rat)
  (hx : x ≤ r) (hy : y ≤ s) : x+y ≤ r+s := by grind
theorem baseline_critical_norm (n a c : Rat) (hn:n≠0) (ha:a≠0) (hc:c≠0) :
    n*(a*c)/(n*a*a*c)=1/a := by grind
theorem dyadic_clock_add (q d e j : Int)
  (h:q+d+e+j=0) : q+j= -(d+e) := by omega
#print axioms conditional_shift_triangle
#print axioms baseline_critical_norm
#print axioms dyadic_clock_add
