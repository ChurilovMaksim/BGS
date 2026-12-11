import Std
/-! Exact rational guards for the analytic-coupling annulus. Not a
formalization of the stationary trace, probability coupling, or field law. -/
namespace Bgs.ExplicitProbeFieldRadius20261211
theorem transfer_gap : 16001*7999 < (16000*8000 : Nat) := by decide
theorem repetition_rate : 6*16001^4 < (25*16000^4 : Nat) := by decide
theorem smoothing_rate : 16001^6 < (5*16000^6 : Nat) := by decide
theorem short_root_rate : 6*16001^2 < (25*16000^2 : Nat) := by decide
#print axioms transfer_gap
#print axioms repetition_rate
#print axioms smoothing_rate
#print axioms short_root_rate
end Bgs.ExplicitProbeFieldRadius20261211
