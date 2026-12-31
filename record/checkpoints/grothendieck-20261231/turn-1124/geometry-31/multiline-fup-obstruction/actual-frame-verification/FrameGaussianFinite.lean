import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

-- All three structural error terms have exponent strictly above the aperture.
theorem actual_frame_margins (q b : ℝ) (hq : 128/100 ≤ q) (hb : 99/100 ≤ b) : 11/20 < (44/100)*q ∧ 11/20 < (56/100)*b ∧ 11/20 < (80/100)*b := by
  constructor
  · linarith
  constructor <;> linarith

-- Both cell-axis mismatch and genuine narrow noise have stronger exponent than model transverse width.
theorem frame_noise_margins : (56/100:ℝ) < 60/100 ∧ (56/100:ℝ) < 40/100+23/100 := by constructor <;> linarith

#print axioms actual_frame_margins
#print axioms frame_noise_margins
