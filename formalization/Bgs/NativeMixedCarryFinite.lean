import Std
/-! Core integer accounting in the mixed-conductor and binary-carry theorems; no quantum theorem is formalized here. -/
namespace NativeMixedCarry
/-- Integer carry-budget transfer used before Hölder on the simultaneous image set. -/
theorem transfer (sb sa distb dista B CG : Nat) (h0:sb≤8*distb) (h1:distb≤B*dista) (h2:dista≤CG*sa) : sb≤8*B*CG*sa := by
  calc sb≤8*distb := h0
       _≤8*(B*dista) := Nat.mul_le_mul_left 8 h1
       _≤8*(B*(CG*sa)) := Nat.mul_le_mul_left 8 (Nat.mul_le_mul_left B h2)
       _=8*B*CG*sa := by simp [Nat.mul_assoc]
/-- The state (-1/2,0), after doubling, displays precisely carry (1,-1) for the all-one word. -/
theorem chartSeam : (3:Int)*(-1)-4*0+2= -1 ∧ (-2:Int)*(-1)+3*0-2=0 := by decide
/-- Each row of the native 2x2 integer map obeys the common quadratic recurrence. -/
theorem sparseRankTwo : (3:Int)*3+(-4)*(-2) = 6*3-1 ∧ (3:Int)*(-4)+(-4)*3=6*(-4) ∧
  (-2:Int)*3+3*(-2)=6*(-2) ∧ (-2:Int)*(-4)+3*3=6*3-1 := by decide
/-- Rational toy control for the proper nonzero exclusion in the two-block Hölder combinatorics. -/
theorem nonzeroWord : (1+80:Nat)^2 - 1 = 2*80+80^2 ∧ (1+80:Nat)^2 ≠ 2*80+80^2 := by decide
/-- Half-open chart permits exactly the negative endpoint, not the positive endpoint. -/
theorem lowerSeam (d u : Int) (hd:0<d) (h:-d≤2*u ∧ 2*u≤0) : -d≤2*u ∧ 2*u<d := by omega
#print axioms transfer
#print axioms chartSeam
#print axioms sparseRankTwo
#print axioms nonzeroWord
#print axioms lowerSeam
end NativeMixedCarry
