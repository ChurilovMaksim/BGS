import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

set_option autoImplicit false

namespace Bgs.PellOnsetRounding

theorem cutoff_base : (5 : ℕ)^17 > 84^6 ∧ (3 : ℕ) * 17 * 100 < 5^8 := by
  constructor <;> norm_num

theorem embedding_guard : ((2 : ℚ) * 14^2)^2 < 8 * 140^2 := by norm_num

theorem lag_tail : (2640 : ℚ) / (5^5 * (11/5) * (1-1/5)) < 1/2 := by norm_num

theorem distance_guard :
    (6 : ℚ)/5 / 4 + (21/4) * ((6 : ℚ)/5)^2 / 16 < 773/1000 := by norm_num

theorem trace_and_void_guards :
    (1 : ℚ) - (773/1000)^2/2 > 701/1000 ∧
    (701 : ℚ)/1000 * (98/100) / 2 > 34/100 ∧
    (34 : ℚ)/100 - 212/1000 > 5/100 := by
  constructor
  · norm_num
  constructor <;> norm_num

end Bgs.PellOnsetRounding
