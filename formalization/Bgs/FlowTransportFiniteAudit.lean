import Mathlib
namespace Bgs.LegacyFlowTransportAudit
theorem casimir_two_nonzero_weights (r rho : ℝ) :
    (r + rho)^2 + (-r-rho)^2 - 2*rho^2 =
      2*r^2 + 4*r*rho := by ring
theorem stationarity_square_identity (x : ℝ) :
    -2*x^2+4*x = 2*(1-(x-1)^2) := by ring
theorem central_action_barrier (t v : ℝ) (ht : 0 < t)
    (hv : v ≤ t/512) :
    (3*t/32+v)-(t/8-v) ≤ -t/64 := by linarith
theorem central_low_strip_barrier (t g v : ℝ) (ht : 0 < t)
    (hg : g ≤ t/8) (hv : v ≤ t/512) :
    (g/2+v)-(t/8-v) ≤ -t/64 := by linarith
#print axioms casimir_two_nonzero_weights
#print axioms stationarity_square_identity
#print axioms central_action_barrier
#print axioms central_low_strip_barrier
end Bgs.LegacyFlowTransportAudit
