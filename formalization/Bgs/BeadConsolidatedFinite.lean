import Lean
/-! Finite algebra/arithmetic in consolidated all-state bead uniqueness.
No ergodic Hilbert transform, probability, Palm joining or uniqueness claim is formalized. -/
namespace Bgs.BeadConsolidatedFinite

def excess (m : Nat) : Nat := m - 1

theorem duplicateRemoval (m : Nat) (hm : 2 ≤ m) :
  excess m - excess (m-1) = 1 := by
  simp [excess]; omega

theorem singletonExcess : excess 1 = 0 := by decide

theorem boundaryFirst : (1/16:Rat) - (3/4)*(3/32) = -(1/128) := by grind

theorem boundarySecond : (1/8:Rat) - (3/4)/2 = -(1/4) := by grind

theorem boundaryThird : (1/8:Rat) + (3/4) - 1 = -(1/8) := by grind

theorem quadraticLocalization : (1/16:Rat) < 2*(1/16) := by grind

theorem uniformCoercivityYoung (a b : Rat) :
  2*a*b ≤ a^2+b^2 := by
  have h : 0 ≤ (a-b)*(a-b) := by
    by_cases hab : b≤a
    · exact Rat.mul_nonneg (by grind) (by grind)
    · have hba : a-b≤0 := by grind
      have hh : 0≤(-(a-b))*(-(a-b)) := Rat.mul_nonneg (by grind) (by grind)
      grind
  grind
#print axioms duplicateRemoval
#print axioms singletonExcess
#print axioms boundaryFirst
#print axioms boundarySecond
#print axioms boundaryThird
#print axioms quadraticLocalization
#print axioms uniformCoercivityYoung
end Bgs.BeadConsolidatedFinite
