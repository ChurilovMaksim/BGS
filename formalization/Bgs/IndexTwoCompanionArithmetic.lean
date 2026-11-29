import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Exact integer phase and outer scalar inequalities for the index-two
companion. This does not formalize the Weyl block calculation or the
spectral point-process argument. -/
namespace Bgs.IndexTwoCompanionArithmetic

theorem odd_phase_residue (b : ℤ) :
    (4*b^2-1) - (2*b+1) = 2*(2*b+1)*(b-1) := by ring

theorem return_distance :
    (1473 : ℚ) / 100000 * (46 / 5) +
      ((1473 : ℚ) / 100000)^2 * 16 / 2 < 1373 / 10000 := by norm_num

theorem folded_cosine_polynomial :
    let x : ℚ := (6/25)*(157/50)
    27/100 < x^2/2-x^4/24 := by norm_num

theorem folded_void_bound :
    62/100 < (1 : ℚ) - 6/25 - 1/10000 -
      (2*(1373/10000))^2 / (2*(27/100)) := by norm_num

end Bgs.IndexTwoCompanionArithmetic

#print axioms Bgs.IndexTwoCompanionArithmetic.odd_phase_residue
#print axioms Bgs.IndexTwoCompanionArithmetic.folded_void_bound
