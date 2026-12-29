import Lean

/-! Exact finite prime witness addresses and cleared rational inequalities
for the physical post-Heisenberg examples. -/
namespace Bgs.NativePrimeCriticalPhysicalWitnessesFinite
def qMinus : Nat := 45833214*3^90+1
def pMinus : Nat := 2*qMinus-1
def qPlus : Nat := 3693626*5^63+1
def pPlus : Nat := 2*qPlus+1
theorem inertAddress : pMinus=800061244000735388772679122871834904391541001774173 := by decide
theorem splitAddress : pPlus=800927466709788760113042371813207864761352539062503 := by decide
theorem simultaneousResidues : pMinus%8=5 ∧ pPlus%8=7 := by decide
theorem inertLargePowerSquares : 3^180>pMinus ∧ 3^180>qMinus := by decide
theorem splitLargePowerSquares : 5^126>qPlus ∧ qPlus^2>pPlus := by decide
theorem cappedShortCost (D:Rat) (h0:0≤D) (h1:D≤1) : D*D≤D := by
  have t : 0≤1-D := by grind
  have q := Rat.mul_nonneg h0 t
  grind
theorem cappedLongCost (D:Rat) (h1:1≤D) : D≤D*D := by
  have t : 0≤D-1 := by grind
  have u : 0≤D := by grind
  have q := Rat.mul_nonneg u t
  grind
theorem lengthOneCounter (k:Nat) (h:k≤8) : k*k≤8*k := by exact Nat.mul_le_mul_right k h
theorem strictHighIndexTwo :
   16*(10^7-6)^2*(2*10^9-9*365)^2*100>1599*(10^7)^2*(2*10^9)^2 := by decide
theorem strictUpperEnvelope : (9+94)^2*10<11*100^2 := by decide
#print axioms inertAddress
#print axioms splitAddress
#print axioms simultaneousResidues
#print axioms inertLargePowerSquares
#print axioms splitLargePowerSquares
#print axioms cappedShortCost
#print axioms cappedLongCost
#print axioms lengthOneCounter
#print axioms strictHighIndexTwo
#print axioms strictUpperEnvelope
end Bgs.NativePrimeCriticalPhysicalWitnessesFinite
