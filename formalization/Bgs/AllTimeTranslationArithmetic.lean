import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Bgs.AllTimeTranslationArithmetic

theorem driftPolyBounds (c : ℝ) (hc : -1 ≤ c) (hc' : c ≤ 1) :
    -4 ≤ 4*c^2+2*c-2 ∧ 4*c^2+2*c-2 ≤ 4 := by
  have hlow := sq_nonneg (c+1/4)
  have hu := mul_nonneg (sub_nonneg.mpr hc') (show 0 ≤ 2*c+3 by linarith)
  constructor <;> nlinarith

theorem nonzeroDrift (c s : ℝ) (hc : -1 ≤ c) (hc' : c ≤ 1)
    (hs : 2/7 ≤ |s|) : -20*s+4*c^2+2*c-2 ≠ 0 := by
  obtain ⟨hlo,hhi⟩ := driftPolyBounds c hc hc'
  intro he
  by_cases h : 0 ≤ s
  · rw [abs_of_nonneg h] at hs
    linarith
  · rw [abs_of_neg (lt_of_not_ge h)] at hs
    linarith

theorem modulationRatio : (392 : ℚ) = 49*8 := by norm_num

end Bgs.AllTimeTranslationArithmetic

#print axioms Bgs.AllTimeTranslationArithmetic.nonzeroDrift
