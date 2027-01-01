import Std
/-! Bounded exact rational arithmetic relevant to proportional fold rounding.
    LP, native spectral independence, weak vacuum, and width UI not formalized. -/

theorem exact_ratio_residual_identity (rho n t a s : Rat)
    (hr : rho ≠ 0) (hg : rho*n+t ≠ 0) :
  (a*n+s)/(rho*n+t) = a/rho+(s-(a/rho)*t)/(rho*n+t) := by grind

theorem half_from_Pell_example :
  ((840 : Rat)/205 - 41/10) * 10 * 1681 = -41 := by grind

theorem Pell_from_half_example :
  ((205 : Rat)/840-10/41)*41*1680 = 10 := by grind

theorem exact_shift_sum_correction (a b c d : Int) :
  a+b+c+d-(a+b+c+d)=0 := by omega

theorem collapsed_width_normalized (m q k : Rat) (hq:q≠0) (hk:k≠0) :
  m*q/(k*q)=m/k := by grind

#print axioms exact_ratio_residual_identity
#print axioms half_from_Pell_example
#print axioms Pell_from_half_example
#print axioms exact_shift_sum_correction
#print axioms collapsed_width_normalized
