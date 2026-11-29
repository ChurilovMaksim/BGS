import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace Bgs.AllPrimeVoidRounding

theorem reference_void_lower :
    (18 : ℚ) / 100 * (5 / 32) + (59 / 100) / 8 - 1000 / 129600 > 94 / 1000 := by
  norm_num

theorem reference_void_upper : (1 : ℚ) / 8 + 25 / 288 < 212 / 1000 := by
  norm_num

theorem short_bgs_void_lower : (1 - ((295 : ℚ) / 1000)^2 / 2) * (7 / 22) > 304 / 1000 := by
  norm_num

theorem split_bgs_pair_excess :
    (5773838 : ℚ) / 10^8 * (1 - ((295 : ℚ) / 1000)^2 / 2)^2
      - 206353 / 10^7 - 5 / 10^16 > 32 / 1000 := by
  norm_num

theorem maximal_bgs_void_upper : (1 : ℚ) / 10^16 + 2 * (2147 / 10^5) < 43 / 1000 := by
  norm_num

theorem generic_short_void_lower :
    (1 - ((13 : ℚ) / 1000)^2 / 2) * (7 / 11 - 11 / 700000) / 2 > 318 / 1000 := by
  norm_num

theorem generic_maximal_void_upper : (1 : ℚ) / 10^16 + 2 * (91 / 10000) < 19 / 1000 := by
  norm_num

end Bgs.AllPrimeVoidRounding
