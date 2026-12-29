import Lean

/-! Finite slope, contraction and block arithmetic only. -/
namespace Bgs.NativeLongChronologicalQuantumApertureNuclearDecayFinite

theorem slopeLower (s : Int) (h1 : -100 ≤ s) (h2 : s ≤ 0) :
    (-73)*(300-4*s) < 100*(-200+3*s) := by omega

theorem slopeUpper (s : Int) (h1 : -100 ≤ s) (h2 : s ≤ 0) :
    100*(-200+3*s) < (-65)*(300-4*s) := by omega

theorem contractionCube : (11 : Nat)^3 > 8*6^2 := by decide

theorem blockCount (l k : Nat) : k*l+l=(k+1)*l := by
    simp [Nat.add_mul]

end Bgs.NativeLongChronologicalQuantumApertureNuclearDecayFinite
#print axioms Bgs.NativeLongChronologicalQuantumApertureNuclearDecayFinite.slopeLower
#print axioms Bgs.NativeLongChronologicalQuantumApertureNuclearDecayFinite.contractionCube
