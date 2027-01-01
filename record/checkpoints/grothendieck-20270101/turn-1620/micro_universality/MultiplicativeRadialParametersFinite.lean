import Std
/-! Bounded exact projective/parameter algebra. Not a formalization of bundle differentiability or physical radial library. -/
theorem projective_det_one_cross_difference (a b c d s t : Rat)
    (h : a*d-b*c=1) :
  (c+d*t)*(a+b*s)-(c+d*s)*(a+b*t)=t-s := by grind

theorem inverse_cocycle_second_derivative_proxy (R r j : Rat)
    (hr : r ≠ 0) :
  (R/r)*r*j=R*j := by grind

theorem product_rule_uniform_proxy (R : Rat) (h : R ≠ 0) :
  (1/(R*R))*R*R=1 := by grind

theorem source_power_separation (ε : Rat) (h : 0 < ε) :
  (1:Rat)/2-3*ε/4 < 1/2-ε/2 ∧
  (1:Rat)/2-ε/2 < 1/2-ε/4 := by grind

theorem radial_pressure_power_margin (ε : Rat) (h : 0 < ε) :
  1-ε < (1-ε/4)-(ε/8)*(2*(1-ε/4)-1) := by
  have hsq : 0 ≤ ε*ε := Rat.mul_nonneg (by grind) (by grind)
  grind

#print axioms projective_det_one_cross_difference
#print axioms inverse_cocycle_second_derivative_proxy
#print axioms product_rule_uniform_proxy
#print axioms source_power_separation
#print axioms radial_pressure_power_margin
