import Mathlib.Tactic

/-! Finite integer constituents of the restored physical-mask proofs.
    These do not formalize the dynamical Gibbs estimates, phase transport,
    or the full analytic conclusions. -/
namespace Bgs.LegacyPhysicalMaskArithmetic

/-- The extra ordinary outgoing pad contains the previous special date. -/
theorem mixed_pad_previous_hit (t H : ℤ) (hH : 1 ≤ H) :
    t - 2*H ≤ t-1 ∧ t-1 < t := by omega

/-- Actual excess budget gives a full inverse power for touched components.
    Twice the exponent of m is 2-2u-B+j. -/
theorem touched_excess_exponent (B j p u : ℤ)
    (hp : 1 ≤ p) (hu : 0 ≤ u) (hrep : p = 1 → 1 ≤ u)
    (hj : j ≤ B - 2*p) : 2 - 2*u - B + j ≤ -2 := by
  by_cases h : p = 1
  · have hh := hrep h
    omega
  · omega

/-- The same budget for an untouched long cycle never introduces a positive
    power of m; no short-edge logarithmic factor is present in that case. -/
theorem untouched_excess_exponent (B j : ℤ) (hj : j ≤ B-2) :
    2 - B + j ≤ 0 := by omega

/-- The fixed threshold gap between original and canonical layouts allows
    each end to slide forward by fewer than J dates. -/
theorem original_gap_after_slide (J L a b : ℤ) (hJ : 0 < J)
    (hL : 101*J ≤ L) (ha : 0 ≤ a) (ha' : a < J)
    (hb : 0 ≤ b) (hb' : b < J) : 100*J ≤ L + b - a := by omega

end Bgs.LegacyPhysicalMaskArithmetic
