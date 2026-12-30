import Mathlib

/-! Elementary scalar stopping kernels only. No martingale, heat-time
limit, spectral law, or trace pressure theorem is formalized here. -/
namespace Bgs.NativeShortHeatTraceFinite

theorem stopped_bound (P P0 M eps : ℝ)
    (hp : 0 ≤ P) (he : eps ≤ 1/2)
    (h : P ≤ P0+M+eps*P) : P ≤ 2*(P0+M) := by
  have hmul : 0 ≤ (1/2-eps)*P := mul_nonneg (by linarith) hp
  nlinarith

theorem stopped_difference (P P0 M eps D : ℝ)
    (hp : P ≤ 2*(P0+M)) (he : 0 ≤ eps)
    (hd : D ≤ M+eps*P) : D ≤ M+2*eps*(P0+M) := by
  have hmul := mul_le_mul_of_nonneg_left hp he
  nlinarith

theorem exit_threshold (R P0 M eps : ℝ)
    (hR : 0 ≤ R) (h0 : P0 ≤ R/4) (he : eps ≤ 1/4)
    (h : R ≤ P0+M+eps*R) : R/2 ≤ M := by
  have hmul : 0 ≤ (1/4-eps)*R := mul_nonneg (by linarith) hR
  nlinarith

end Bgs.NativeShortHeatTraceFinite
