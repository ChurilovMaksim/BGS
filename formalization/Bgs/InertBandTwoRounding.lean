import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace Bgs.InertBandTwoRounding

theorem clock_root_upper :
    (738003 : ℚ) / 100000000 < ((8591 : ℚ) / 100000)^2 := by norm_num

theorem signed_deficit_upper :
    ((8591 : ℚ) / 100000 + (267 : ℚ) / 100 * (491 : ℚ) / 1000000)^2
      - (2062289 : ℚ) / 100000000 < -(13 : ℚ) / 1000 := by norm_num

theorem capped_deficit_upper :
    (2 * (-(13 : ℚ) / 1000) + (4 : ℚ) / 1000000000) / 25
      < -(1039 : ℚ) / 1000000 := by norm_num

#print axioms clock_root_upper
#print axioms signed_deficit_upper
#print axioms capped_deficit_upper

end Bgs.InertBandTwoRounding
