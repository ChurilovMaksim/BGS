import Bgs.Mathlib.TwoClock

/-! Narrow finite CUE normalization audit. These are arithmetic identities
only; no statement about DPP small-gap limits or stable distributions. -/
namespace Bgs.Mathlib.LegacyCueAudit
open BigOperators

theorem ordered_pair_square_counts (N : ℤ) :
    (N * (N - 1))^2 =
      2*N*(N-1) + 4*N*(N-1)*(N-2) + N*(N-1)*(N-2)*(N-3) := by
  ring

-- Reuse existing finite CUE Gram summation (the inverse chord-square
-- expectation has the same arithmetic sum).
theorem p2_mean_normalization (N : ℕ) (hN : 1 ≤ N) :
    ∑ m ∈ Finset.Ico 1 N, ((N : ℝ) - m) * m =
      (N : ℝ) * ((N : ℝ)^2 - 1) / 6 := by
  rw [Bgs.Mathlib.sum_range_sub_mul]

theorem pole_near_constant (pi : ℝ) :
    2 * (pi / 2)^2 / (12 * 2 * pi) = pi / 48 := by
  by_cases h : pi = 0
  · simp [h]
  · field_simp
    ring

theorem tail_pair_constant (pi : ℝ) :
    2 * (pi / 2)^4 / (12 * pi) = pi^3 / 96 := by
  by_cases h : pi = 0
  · simp [h]
  · field_simp
    ring

#print axioms ordered_pair_square_counts
#print axioms p2_mean_normalization
#print axioms pole_near_constant
#print axioms tail_pair_constant
end Bgs.Mathlib.LegacyCueAudit
