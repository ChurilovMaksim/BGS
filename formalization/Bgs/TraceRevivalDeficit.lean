import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Scalar arithmetic behind the bounded trace revival witness. The point
process, Fourier variance and Sobolev minimization are not formalized. -/
namespace Bgs.TraceRevivalDeficit

/-- Replacing the unbounded magnitude by the cap leaves at most the
excess of the common mass above its mean. -/
theorem clipped_tail {y z a : ℝ} (h : y ≤ z + a) :
    y ≤ min y (1 + a) + max (z - 1) 0 := by
  by_cases h' : y ≤ 1 + a
  · rw [min_eq_left h']
    have h0 : 0 ≤ max (z - 1) 0 := le_max_right _ _
    linarith
  · rw [min_eq_right (le_of_not_ge h')]
    have hm : z - 1 ≤ max (z - 1) 0 := le_max_left _ _
    linarith

/-- A fixed cap plus the deficit never exceeds the cap itself under
the common pointwise mass envelope. -/
theorem clipped_range {y z a : ℝ} (h : y ≤ z + a) :
    min y (1 + a) + max (1-z) 0 ≤ 1 + a := by
  by_cases hz : 1 ≤ z
  · rw [max_eq_right (by linarith), add_zero]
    exact min_le_right _ _
  · rw [max_eq_left (by linarith)]
    have hy := min_le_left y (1+a)
    linarith

/-- The expected two positive parts agree whenever the mean is one. -/
theorem positive_parts (z : ℝ) :
    max (z - 1) 0 - max (1 - z) 0 = z - 1 := by
  by_cases h : 1 ≤ z
  · rw [max_eq_left (by linarith), max_eq_right (by linarith)]
    linarith
  · rw [max_eq_right (by linarith), max_eq_left (by linarith)]
    linarith

/-- The alternating four-term lower bound for the semicircle Fourier
coefficient at πLb=9/10, wholly in rational arithmetic. -/
theorem semicircle_fourier_guard :
    (29 : ℚ)/45 < 1 - (9/10 : ℚ)^2/2 + (9/10 : ℚ)^4/12 - (9/10 : ℚ)^6/144 := by
  norm_num

end Bgs.TraceRevivalDeficit

#print axioms Bgs.TraceRevivalDeficit.clipped_tail
#print axioms Bgs.TraceRevivalDeficit.clipped_range
#print axioms Bgs.TraceRevivalDeficit.positive_parts
#print axioms Bgs.TraceRevivalDeficit.semicircle_fourier_guard
