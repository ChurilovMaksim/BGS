import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace Bgs.ElevenPowerClockRounding

theorem unfolded_displacement_upper :
    (3 : ℚ) / 1100 + (36 / 5000) * (10 / 33) + 36 / 1210000 < 1 / 200 := by
  norm_num

theorem grid_ratio_upper : (12 : ℚ) / 11 < ((21 : ℚ) / 20)^2 := by
  norm_num

theorem bare_energy_upper :
    (738002 : ℚ) / 10^8 + 11 / 120 * (34 / 400) + 2 * (34 / 100)^2 / 11^4
      < ((1233 : ℚ) / 10000)^2 := by
  norm_num

theorem signed_deficit_upper :
    ((1233 : ℚ) / 10000 + (267 / 100) * (525 / 100000))^2
      - ((206229 : ℚ) / 10^7 - 5 / 11^4) < -(14 : ℚ) / 10000 := by
  norm_num

theorem clipped_deficit_upper :
    (2 * (-(14 : ℚ) / 10000) + 4 / 10^9) / 25 < -(11199 : ℚ) / 10^8 := by
  norm_num

set_option exponentiation.threshold 400 in
theorem literal_coupling_cutoff : (11 : ℕ)^301 < 10^316 ∧ (10 : ℕ)^316 < 11^308 := by
  constructor <;> decide

end Bgs.ElevenPowerClockRounding
