import Mathlib.Tactic.NormNum

/-! Exact finite arithmetic for the index-seven spectral tests.
The Weyl cycle decomposition and probabilistic inequalities are separate. -/
namespace Bgs.IntegralDeckCycleArithmetic

def residueAction (n : ℕ) : ℕ := (4*n)%7

theorem indexSevenCycles :
    residueAction 0=0 ∧
    residueAction 1=4 ∧ residueAction 4=2 ∧ residueAction 2=1 ∧
    residueAction 3=5 ∧ residueAction 5=6 ∧ residueAction 6=3 := by
  decide

theorem poweredGap :
    ((4 : ℚ)/7 - ((4 : ℚ)/7)^2/2) - (3/7)*(4/7) = 8/49 := by
  norm_num

theorem twoWindowGap :
    ((2 : ℚ)/7 - (3/2)*((2 : ℚ)/7)^2) - (1/7)*(2/7) = 6/49 := by
  norm_num

end Bgs.IntegralDeckCycleArithmetic

#print axioms Bgs.IntegralDeckCycleArithmetic.indexSevenCycles
#print axioms Bgs.IntegralDeckCycleArithmetic.poweredGap
