import Std
import Std.Tactic

/-! Scoped integer adjugate identity and finite net arithmetic only. -/
namespace Bgs.NativeHomoclinicNetFinite

theorem adjugateVector (a b c d u v : Int) :
  a*(d*u-b*v)+b*(-c*u+a*v)=(a*d-b*c)*u ∧
  c*(d*u-b*v)+d*(-c*u+a*v)=(a*d-b*c)*v := by
  constructor
  · simp [Int.mul_sub, Int.mul_add, Int.sub_mul, ← Int.mul_assoc, Int.mul_neg, Int.neg_mul]
    rw [Int.mul_comm b a]
    omega
  · simp [Int.mul_sub, Int.mul_add, Int.sub_mul, ← Int.mul_assoc, Int.mul_neg, Int.neg_mul]
    rw [Int.mul_comm c d, Int.mul_comm c b, Int.mul_comm d a]
    omega

theorem finiteDiscriminantNonSquare : ∀ a b : Fin 64,
  a.val > 2 → a.val*a.val ≠ b.val*b.val+4 := by decide

#print axioms adjugateVector
#print axioms finiteDiscriminantNonSquare
end Bgs.NativeHomoclinicNetFinite
