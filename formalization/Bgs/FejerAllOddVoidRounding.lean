import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace Bgs.FejerAllOddVoidRounding

theorem long_match_margin :
    (1 : ℚ)/6 + 1265 / 10^6 < 168 / 1000 ∧
    (168 : ℚ)/1000 + 2 / 1000 < 17018 / 100000 := by
  constructor <;> norm_num

theorem mixed_prime_margin :
    (1 : ℚ)/5 - 1265 / 10^6 > 198 / 1000 ∧
    (198 : ℚ)/1000 > 17211 / 100000 + 2 / 1000 := by
  constructor <;> norm_num

theorem short_return_margin :
    (1 - ((1898 : ℚ)/10^6)^2 / 2) * (7 / 22) > 31 / 100 := by
  norm_num

theorem envelope_transport_rounding :
    (16 : ℚ) < ((1265 : ℚ)/10^6)^2 * 10^7 ∧
    (36 : ℚ) < ((1898 : ℚ)/10^6)^2 * 10^7 := by
  constructor <;> norm_num

end Bgs.FejerAllOddVoidRounding
