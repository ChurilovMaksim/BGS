import Mathlib.Tactic

/-! Exact rational constituent in TRACE-084.
This checks the finite prime-range numerical envelope, not the spectral
estimate leading to the envelope or any asymptotic statement. -/
namespace Bgs.LegacyTrace084Bound

theorem exact_envelope :
    ((1 : ℚ) - 2 * (66033 / 160000) * (1 / 10000)) ^ 2 =
      639894351560357089 / 640000000000000000 := by norm_num

theorem downward_rounded_lower :
    (9998349243130579 : ℚ) / 10000000000000000 <
      ((1 : ℚ) - 2 * (66033 / 160000) * (1 / 10000)) ^ 2 := by norm_num

theorem old_decimal_is_above_envelope :
    ((1 : ℚ) - 2 * (66033 / 160000) * (1 / 10000)) ^ 2 <
      (9998349243130581 : ℚ) / 10000000000000000 := by norm_num

end Bgs.LegacyTrace084Bound
