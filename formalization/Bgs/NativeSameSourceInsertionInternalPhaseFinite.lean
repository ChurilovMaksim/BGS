import Lean

/-! Finite algebraic controls. The local physical amplitude, nonstationary
phase and periodic transfer mixing estimates remain analytic. -/
namespace Bgs.NativeSameSourceInsertionInternalPhaseFinite

theorem squareTwo (a b : Rat) : (a+b)*(a+b)=a*a+b*b+2*a*b := by grind
theorem orderedDistinct (sq diag distinct : Rat) (h : sq=diag+distinct) :
    distinct=sq-diag := by grind
theorem restrictPositive (kept removed : Rat) (h : 0 ≤ removed) :
    kept ≤ kept+removed := by grind
theorem errorCount (n rho e : Rat) (_hn : 0 ≤ n) (hr : 0 ≤ rho) (he : e ≤ n) :
    rho*e ≤ rho*n := Rat.mul_le_mul_of_nonneg_left he hr
theorem internalCrossBin (all selected cross : Rat) (h : all=selected+cross) :
    cross=all-selected := by grind

end Bgs.NativeSameSourceInsertionInternalPhaseFinite
