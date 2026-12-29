import Lean

/-! Finite algebraic kernels. The chronological cluster reconstruction,
collective column bound, and orbit correction are analytic. -/
namespace Bgs.NativeOneAnchoredOtherCyclicUnionFinite

theorem cumulativeRange (a b : Int) (ha : a=0 ∨ a= -1) (hb : b=0 ∨ b= -1) :
    -1≤a-b ∧ a-b≤1 := by omega

theorem twoStartIE (a b : Int) (ha : a=0 ∨ a=1) (hb : b=0 ∨ b=1) :
    a+b-a*b=0 ∨ a+b-a*b=1 := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;> decide

theorem reconstructedFirstWord (u v : List Nat) (r : Nat) (h1 : u.length=r)
     : (u++v).take r=u := by simp [← h1]

theorem coverLengthPairs (r ell k : Nat) (h : k*r≤ell) :
    (2*k)*r≤2*ell := by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left 2 h

end Bgs.NativeOneAnchoredOtherCyclicUnionFinite
