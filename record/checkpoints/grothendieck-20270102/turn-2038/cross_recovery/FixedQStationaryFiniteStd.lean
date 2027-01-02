import Std

/-! Bounded finite identities only for fixed-order stationary geometry.
The analytic cone, signed trace estimates and stationary expansion are not formalized. -/

def fixedQsigmaStd (x1 x2 y1 y2 : Int) : Int := x1*y2-x2*y1

theorem fixed_q_sigma_shift_std (N x1 x2 y1 y2 a1 a2 b1 b2 : Int) :
    fixedQsigmaStd (x1+N*a1) (x2+N*a2) (y1+N*b1) (y2+N*b2)
       - fixedQsigmaStd x1 x2 y1 y2 =
    N*(fixedQsigmaStd a1 a2 y1 y2 + fixedQsigmaStd x1 x2 b1 b2
       + N*fixedQsigmaStd a1 a2 b1 b2) := by
  unfold fixedQsigmaStd
  grind

theorem fixed_q_three_gap_sum_std (x1 x2 x3 v1 v2 v3 : Rat) :
    (x1+v1-x2)+(x2+v2-x3)+(x3+v3-x1)=v1+v2+v3 := by
  grind

theorem fixed_q_four_gap_sum_std (x1 x2 x3 x4 v1 v2 v3 v4 : Rat) :
    (x1+v1-x2)+(x2+v2-x3)+(x3+v3-x4)+(x4+v4-x1)=v1+v2+v3+v4 := by
  grind

theorem fixed_q_cumulative_gap_std (x1 x2 x3 x4 v1 v2 v3 : Rat) :
    (x1+v1-x2)+(x2+v2-x3)+(x3+v3-x4)=x1-x4+v1+v2+v3 := by
  grind

theorem fixed_q_det_multiplier_std (a : Rat) (ha : a ≠ 0) :
    (a-1)*(a⁻¹-1) = -a*(1-a⁻¹)^2 := by
  grind

#print axioms fixed_q_sigma_shift_std
#print axioms fixed_q_three_gap_sum_std
#print axioms fixed_q_four_gap_sum_std
#print axioms fixed_q_cumulative_gap_std
#print axioms fixed_q_det_multiplier_std
