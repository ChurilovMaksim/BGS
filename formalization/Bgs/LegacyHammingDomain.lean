import Mathlib.Tactic

/-! Exact two-word obstruction for the dephasing-domain extension
of the Hamming Gram comparison in TRACE-1377. This is not a proof
of the full occupation kernel theorem. -/
namespace Bgs.LegacyHammingDomain

theorem two_word_negative {w : ℝ} (hw : 1 < w) :
    2 - 2*w^2 < 0 := by
  nlinarith [sq_nonneg (w-1)]

theorem two_word_nonnegative {w : ℝ} (h0 : 0 ≤ w) (h1 : w ≤ 1) :
    0 ≤ 2 - 2*w^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h1) h0]

end Bgs.LegacyHammingDomain

#print axioms Bgs.LegacyHammingDomain.two_word_negative
#print axioms Bgs.LegacyHammingDomain.two_word_nonnegative
