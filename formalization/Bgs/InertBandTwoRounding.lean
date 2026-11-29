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

def uniformRatioUpper : ℚ := 1000001 / 1000000

theorem uniform_clock_rms_upper :
    ((909 : ℚ) / 1000 * uniformRatioUpper / 10000
      + ((65 : ℚ) / 100) * (457 / 1000) * uniformRatioUpper^2 / (3464 / 1000)
      + ((443 : ℚ) / 2) * uniformRatioUpper / 100000000) / 4
      < (2147 : ℚ) / 100000 := by norm_num [uniformRatioUpper]

theorem uniform_signed_deficit_upper :
    ((85908 : ℚ) / 1000000 + (267 : ℚ) / 100 * (2147 : ℚ) / 100000)^2
      - ((206229 : ℚ) / 10000000 - 5 / 10^16) < -(1 : ℚ) / 10000 := by norm_num

theorem uniform_capped_deficit_upper :
    (-(2 : ℚ) / 10000 + (4 : ℚ) / 1000000000) / 25
      < -(799 : ℚ) / 100000000 := by norm_num

#print axioms uniform_clock_rms_upper
#print axioms uniform_signed_deficit_upper
#print axioms uniform_capped_deficit_upper

def nonmaxAmplitudeLower : ℚ := 1 - ((161 : ℚ) / 1000)^2 / 2

theorem nonmax_signed_excess_lower :
    ((5773838 : ℚ) / 100000000) * nonmaxAmplitudeLower^2
      - (206353 : ℚ) / 10000000 - 5 / 10^16 > (356 : ℚ) / 10000 := by
  norm_num [nonmaxAmplitudeLower]

theorem nonmax_void_lower :
    let y : ℚ := 10 * ((334 : ℚ) / 1000)^2
    nonmaxAmplitudeLower * (1 - y / 6 + y^2 / 120 - y^3 / 5040) / 2
      > (4067 : ℚ) / 10000 := by norm_num [nonmaxAmplitudeLower]

#print axioms nonmax_signed_excess_lower
#print axioms nonmax_void_lower

end Bgs.InertBandTwoRounding
