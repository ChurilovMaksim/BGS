import Lean
/-! Exact finite ingredients only; no formalization of the full heat comparison or local Sine conclusion. -/
namespace Bgs.NativeFourLowModeControlFinite
theorem chartDualError (a n e : Rat) : (2*a*n)*e + (2*a*n)*e=4*a*n*e := by grind
theorem exactCoverExponent (n : Nat) : (n^19)*(n^2)=n^21 := by grind
theorem fourModeBudget (n : Nat) : (n^8)*(n^2)*(n^2)=n^12 := by grind
theorem frameWordBudget (n : Nat) : n^15*n^4=n^19 := by grind
theorem gapExponent (n : Nat) : n^2*(n^21)^2=n^44 := by grind
theorem smoothingPayoff (n : Nat) : n^44*n^3=n^47 := by grind
theorem rowFilter (g a b : Rat) : g*(a+b)=g*a+g*b := by grind
theorem perturbFrame (x e : Rat) : (x+e)^2-x^2=e*(2*x+e) := by grind
theorem telescopingUnitCost (a : Rat) (l : List Rat) : (a::l).sum = a+l.sum := by simp
theorem localInverse (x y r : Rat) (hx : x ≤ r/2) (hy : y≤r/2) : x+y≤r := by grind
theorem fiberDomination (a n h : Rat) (hn : 0≤n) (ha : a≤h) : n*a≤n*h :=
    Rat.mul_le_mul_of_nonneg_left ha hn
#print axioms chartDualError
#print axioms exactCoverExponent
#print axioms fourModeBudget
#print axioms frameWordBudget
#print axioms gapExponent
#print axioms smoothingPayoff
#print axioms rowFilter
#print axioms perturbFrame
#print axioms telescopingUnitCost
#print axioms localInverse
#print axioms fiberDomination
end Bgs.NativeFourLowModeControlFinite
