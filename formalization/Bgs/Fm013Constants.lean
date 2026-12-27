import Mathlib

namespace Bgs.LegacyFm013

/-- Cleared positive fourth-power comparison for the first-time bound in FM-013 (13). -/
theorem first_time_gaussian_bound : (4 * 41 * 40^4 : ℕ) < 4^4 * 39^4 := by
  norm_num

/-- Cleared positive fourth-power comparison for the second-time bound in FM-013 (13). -/
theorem second_time_gaussian_bound : (4 * 1301 * 320^4 : ℕ) < 9^4 * 319^4 := by
  norm_num

/-- The exact Frobenius norm-squared identity for a determinant-one matrix,
    in entry coordinates. This only covers a constituent of the Gaussian estimate. -/
theorem det_add_gram {a b c d : ℝ} (h : a*d-b*c=1) :
    (1+a^2+b^2)*(1+c^2+d^2)-(a*c+b*d)^2 = 2+a^2+b^2+c^2+d^2 := by
  calc
    _ = 1+a^2+b^2+c^2+d^2+(a*d-b*c)^2 := by ring
    _ = _ := by rw [h]; ring

theorem det_sub_identity {a b c d : ℝ} (h : a*d-b*c=1) :
    (a-1)*(d-1)-b*c = 2-(a+d) := by linarith [h]

end Bgs.LegacyFm013
