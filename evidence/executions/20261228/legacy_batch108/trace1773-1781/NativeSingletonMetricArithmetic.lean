import Std
/-! Exact rational-arithmetic gates for the high-tower native singleton
metric inverse. Analytic covariance inversion and Mahler bound are separate
proofs; this file certifies the displayed numerical margins only. -/
namespace Bgs.NativeSingletonMetricArithmetic
set_option maxHeartbeats 0
set_option maxRecDepth 10000

theorem sqrt32_bound : (32*100 : Nat) < 57^2 := by decide
-- 5.7*(700^3*100 + 20*10*10^6)*10^-80 < 2*10^-69.
theorem response_defect :
  (57*(700^3*100 + 20*10*10^6) : Nat) < 20*10^11 := by decide
-- 50000*40000^7 < 10^37.
theorem triangular_amplification : (50000*40000^7 : Nat) < 10^37 := by decide
-- 64001 + 48*10^37 ≤ 5*10^38.
theorem diagonal_residual : (64001+48*10^37 : Nat) ≤ 5*10^38 := by decide
-- sqrt(37)*5*10^38 ≤ 4*10^39.
theorem polynomial_l2_margin : (37*25*10^76 : Nat) ≤ 16*10^78 := by decide
-- 2^36*4*10^39/3 < 10^50.
theorem mahler_margin : (2^36*4*10^39 : Nat) < 3*10^50 := by decide
theorem coefficient_margin : (10^50+6*10^37+6 : Nat) < 10^51 := by decide
-- 10^-86+20*2*10^-69 < 5*10^-68.
theorem rough_entry : (1+40*10^17 : Nat) < 5*10^18 := by decide
-- (9/6)*(7*54)^3*3*(51/1000)^2 < 10^6.
theorem cubic_difference :
  (9*(7*54)^3*3*51^2 : Nat) < 6*10^6*1000^2 := by decide
-- Higher-order tail, within c0*tau^3/8 with c0=10^-4.
theorem cubic_tail : (32*(700*10)^4*10^4 : Nat) < 10^80 := by decide
-- epsilon=10^-246 is below c0*tau^3/2.
theorem observation_gate : (2 : Nat) < 10^2 := by decide
-- 10^51*2*10^-69 < 1/2.
theorem absorption : (4 : Nat) < 10^18 := by decide
-- final radius < 10^-3, a conservative calibration lower amplitude.
theorem calibration : (2 : Nat) < 10^32 := by decide
end Bgs.NativeSingletonMetricArithmetic
#print axioms Bgs.NativeSingletonMetricArithmetic.response_defect
#print axioms Bgs.NativeSingletonMetricArithmetic.triangular_amplification
#print axioms Bgs.NativeSingletonMetricArithmetic.mahler_margin
#print axioms Bgs.NativeSingletonMetricArithmetic.cubic_difference
#print axioms Bgs.NativeSingletonMetricArithmetic.absorption
