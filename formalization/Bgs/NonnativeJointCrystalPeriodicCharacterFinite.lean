import Lean

/-! Finite algebraic kernels for the simultaneous comparison construction.
The true logarithmic trace estimate, analytic common inverse and matching
limit are not formalized by these statements. -/
namespace Bgs.NonnativeJointCrystalPeriodicCharacterFinite

/-- The same reset moment cancels from the interfamily target difference. -/
theorem commonReservoirTarget (pi0 p0 reset : Int) :
 (pi0-reset)-(p0-reset)=pi0-p0 := by omega

/-- The common original coordinate cancels from two matched label lifts. -/
theorem commonLabelDisplacement (x a b j : Int) :
 (x+a+j)-(x+b)-j=a-b := by omega

/-- The determinant phase of an integer unfolded shift is trivial. -/
theorem integerShiftDeterminantMod (j n : Nat) : (j*n)%n=0 := by
  rw [Nat.mul_comm]; exact Nat.mul_mod_right n j

/-- A fixed word has h possible positions for a single residual insertion. -/
theorem singleInsertionWeight (h t : Nat) : (List.replicate h t).sum=h*t := by
  simp

end Bgs.NonnativeJointCrystalPeriodicCharacterFinite

#print axioms Bgs.NonnativeJointCrystalPeriodicCharacterFinite.commonReservoirTarget
#print axioms Bgs.NonnativeJointCrystalPeriodicCharacterFinite.commonLabelDisplacement
#print axioms Bgs.NonnativeJointCrystalPeriodicCharacterFinite.integerShiftDeterminantMod
#print axioms Bgs.NonnativeJointCrystalPeriodicCharacterFinite.singleInsertionWeight
