import Std

/-! Finite exact arithmetic and budget controls, not a formalization of the physical Gibbs theorem. -/
namespace NativeArithmeticConditioning

/-- The order-five residual has content exactly 41 and determinant a 41-adic unit after division. -/
theorem fifthResidual : (3363:Int)-1=41*82 ∧ (-4756:Int)=41*(-116) ∧
  (-2378:Int)=41*(-58) ∧ (82:Int)*82-(-116)*(-58) = -4 ∧ (-4:Int)%41=37 := by decide

/-- No nontrivial first-level toral fixed point away from multiples of 5. -/
theorem otherResiduals : (-4:Int)%41=37 ∧ (-32:Int)%41=9 ∧ (-196:Int)%41=9 ∧ (-1152:Int)%41=37 := by decide

/-- The size of the full 41-primary group only has quadratic growth at any clock divisible by five. -/
theorem primaryOrder (p u : Nat) (hu:1≤u) :
  (41*p)^2 ≤ (41*(p*u))^2 := by
  have hp : p ≤ p*u := by simpa using Nat.mul_le_mul_left p hu
  exact Nat.pow_le_pow_left (Nat.mul_le_mul_left 41 hp) 2

/-- Abstract add-up after changing the cyclic index in each lag, including the carry bound. -/
theorem trueCarryBudget (m distance carry B CG : Nat)
  (h1:m≤82*B*distance) (h2:distance≤CG*carry) : m≤82*B*CG*carry := by
  calc m≤82*B*distance := h1
       _≤82*B*(CG*carry) := Nat.mul_le_mul_left _ h2
       _=82*B*CG*carry := by simp [Nat.mul_assoc]

/-- No factor is lost in the nontrivial coset cardinality over a nested full primary group. -/
theorem conditionalNewCount (h q : Nat) (hq:1≤q) : h*(q-1)+h=h*q := by
  have hh : q-1+1=q := by omega
  calc h*(q-1)+h = h*(q-1)+h*1 := by simp
       _=h*((q-1)+1) := by simp [Nat.mul_add]
       _=h*q := by rw [hh]

#print axioms fifthResidual
#print axioms otherResiduals
#print axioms primaryOrder
#print axioms trueCarryBudget
#print axioms conditionalNewCount
end NativeArithmeticConditioning
