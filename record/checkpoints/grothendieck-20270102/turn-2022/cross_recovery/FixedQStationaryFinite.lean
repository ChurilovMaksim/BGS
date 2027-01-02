import Mathlib

/-! Bounded finite identities only; not a formalization of the native analytic theorem. -/

def fixedQsigma (x1 x2 y1 y2 : ℤ) : ℤ := x1*y2-x2*y1

theorem fixed_q_sigma_shift (N x1 x2 y1 y2 a1 a2 b1 b2 : ℤ) :
    fixedQsigma (x1+N*a1) (x2+N*a2) (y1+N*b1) (y2+N*b2)
       - fixedQsigma x1 x2 y1 y2 =
    N*(fixedQsigma a1 a2 y1 y2 + fixedQsigma x1 x2 b1 b2
       + N*fixedQsigma a1 a2 b1 b2) := by
  unfold fixedQsigma
  ring

theorem fixed_q_three_gap_sum (x1 x2 x3 v1 v2 v3 : ℚ) :
    (x1+v1-x2)+(x2+v2-x3)+(x3+v3-x1)=v1+v2+v3 := by
  ring

theorem fixed_q_four_gap_sum (x1 x2 x3 x4 v1 v2 v3 v4 : ℚ) :
    (x1+v1-x2)+(x2+v2-x3)+(x3+v3-x4)+(x4+v4-x1)=v1+v2+v3+v4 := by
  ring

theorem fixed_q_cumulative_gap (x1 x2 x3 x4 v1 v2 v3 : ℚ) :
    (x1+v1-x2)+(x2+v2-x3)+(x3+v3-x4)=x1-x4+v1+v2+v3 := by
  ring

theorem fixed_q_det_multiplier (a : ℚ) (ha : a ≠ 0) :
    (a-1)*(a⁻¹-1) = -a*(1-a⁻¹)^2 := by
  field_simp [ha] <;> ring

#print axioms fixed_q_sigma_shift
#print axioms fixed_q_three_gap_sum
#print axioms fixed_q_four_gap_sum
#print axioms fixed_q_cumulative_gap
#print axioms fixed_q_det_multiplier
