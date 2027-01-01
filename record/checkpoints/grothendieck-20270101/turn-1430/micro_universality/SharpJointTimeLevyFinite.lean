import Std
/-! Bounded rational algebra behind kernel-ratio monotonicity and radial split.
    No hyperbolic-function inequality or stochastic flow is formalized. -/
theorem poisson_ratio_cross (r s : Rat) :
    r*(1+s*s)-s*(1+r*r)=(r-s)*(1-r*s) := by grind

theorem poisson_ratio_positive (r s : Rat) (h1 : r ≥ s) (h2 : r*s ≤ 1) :
    r*(1+s*s)-s*(1+r*r) ≥ 0 := by
  have ha : r-s ≥ 0 := by grind
  have hb : 1-r*s ≥ 0 := by grind
  have hm := Rat.mul_nonneg ha hb
  grind

theorem near_past_shift (h R v tau : Rat) (hv : v=h+R-2*tau) :
    v/2+2*tau=h+R-v/2 := by grind

#print axioms poisson_ratio_cross
#print axioms poisson_ratio_positive
#print axioms near_past_shift
