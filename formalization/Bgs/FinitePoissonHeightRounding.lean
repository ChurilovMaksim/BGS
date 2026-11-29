import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace Bgs.FinitePoissonHeightRounding

theorem pinned_gap :
    (315 : ℚ) / 10^5 - 45 / 10^9 - 2 / 10^5 > 312 / 10^5 := by norm_num

theorem first_tower_gap :
    (2 : ℚ) / 1000 - 19 / 10^4 - 2 / 10^5 = 8 / 10^5 := by norm_num

theorem taller_tower_gap :
    (315 : ℚ) / 10^5 - 228 / 10^5 - 2 / 10^5 = 85 / 10^5 := by norm_num

theorem exponential_tail_guard : ((27 : ℚ) / 10)^11 * (5 / 4) > 64000 := by norm_num

theorem tower_root_guard : (2072 : ℚ) / 10^6 < ((4553 : ℚ) / 10^5)^2 := by norm_num

end Bgs.FinitePoissonHeightRounding
