import Std
namespace Bgs.NearPeriodScale

/-- Rational common tolerance a/b is preserved when a p-column splits into k q-columns;
    no divisibility of the admitted error count assumed. -/
theorem refineTileCount (p k t u a b : Nat) (hu : u ≤ k*t) (ht : b*t ≤ a*p) :
    b*u ≤ a*(k*p) := by
  calc b*u ≤ b*(k*t) := Nat.mul_le_mul_left b hu
       _ = k*(b*t) := by ac_rfl
       _ ≤ k*(a*p) := Nat.mul_le_mul_left k ht
       _ = a*(k*p) := by ac_rfl

/-- A nonnegative square weight on the union is bounded by the sum of its restrictions.
    The signed version fails; the explicit two-set guard witnesses the distinction. -/
theorem coverWeight (a b : Bool) (x : Nat) :
    (if a || b then x else 0) ≤ (if a then x else 0)+(if b then x else 0) := by
  cases a <;> cases b <;> simp
theorem cancelledSetsNotUnion :
    (100:Int) + (-100) = 0 ∧ (-100:Int) + 100 = 0 ∧ (100:Int)+(-100)+100 ≠ 0 := by decide
end Bgs.NearPeriodScale
