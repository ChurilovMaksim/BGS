import Std
/-! Finite strict margins for the entire-prefix corollary; not the native
analytic transfer or any full BGS result. -/
namespace Bgs.ClusteredCarryFullPrefixFinite
/-- All four main entropy margins exceed .01, denominators cleared by 10^5. -/
theorem four_main_margins :
  132850+5000+1000<145530 ∧ 84505+5000+1000<168399 ∧
  53740+5000+1000<182952 ∧ 49580+5000+1000<62370 := by decide
/-- The three rooted-primitive excision entropy margins exceed .01. -/
theorem primitive_margins : 84505+1000<86700 ∧ 53740+1000<86700 ∧ 49580+1000<86700 := by decide
/-- A nonempty certificate budget q≥1 forces its integer duration at least
one full budget denominator. This is the cleared threshold used in m≥L/ρ. -/
theorem nonempty_budget (m q denom : Nat) (hq : 1≤q) (h : q*denom≤m) : denom≤m := by
  have hw : 1*denom≤q*denom := Nat.mul_le_mul_right denom hq
  simpa using Nat.le_trans hw h
end Bgs.ClusteredCarryFullPrefixFinite
#print axioms Bgs.ClusteredCarryFullPrefixFinite.four_main_margins
#print axioms Bgs.ClusteredCarryFullPrefixFinite.primitive_margins
#print axioms Bgs.ClusteredCarryFullPrefixFinite.nonempty_budget
