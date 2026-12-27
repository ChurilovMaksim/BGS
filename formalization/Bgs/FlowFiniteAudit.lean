import Mathlib

/-! Scalar normalization checks for BGS-FLOW-005/006/008.
Not a formalization of the stochastic generators or their limits. -/
namespace Bgs.LegacyFlowAudit

theorem stopped_control_constant (x : ℝ) (hx0 : 0 ≤ x)
    (hx1 : x ≤ 1/4) : (1+x)^2/(1-x) ≤ 25/12 := by
  rw [div_le_iff₀ (by linarith : 0 < 1-x)]
  nlinarith [mul_nonneg hx0 (sub_nonneg.mpr hx1)]

theorem pinsker_constant : (25 : ℝ)/48 ≤ 1 := by norm_num

theorem variance_raw (r : ℝ) :
    (6 : ℝ)/(2*(1/2))*(1-r) = 6*(1-r) := by ring

theorem variance_reversible (r : ℝ) :
    (6 : ℝ)/(2*(3/2))*(1-r) = 2*(1-r) := by ring

theorem variance_gap (r : ℝ) (hr0 : 0 < r) (hr1 : r < 1) :
    2*(1-r^2) < 6*(1-r) := by
  have h : 0 < (1-r)*(2-r) := mul_pos (by linarith) (by linarith)
  nlinarith

theorem quartic_time_scaling (c : ℝ) :
    2*c/2 = c := by ring

#print axioms stopped_control_constant
#print axioms pinsker_constant
#print axioms variance_raw
#print axioms variance_reversible
#print axioms variance_gap
#print axioms quartic_time_scaling
end Bgs.LegacyFlowAudit
