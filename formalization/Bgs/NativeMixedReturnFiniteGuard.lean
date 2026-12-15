import Lean

/-! Elementary exact guards only. No analytic sublevel bound, packet
propagation, Hardy norm inequality, or quantum limit is formalized. -/
namespace BGS.NativeMixedReturnFiniteGuard

theorem external_center (a b x y : Int) :
    -(a * (-x) - b * y) = a * x + b * y := by
  rw [Int.mul_neg]
  omega

theorem stable_shear_numerator :
    (-196 : Int) * 125 + 4900 - 6 = -19606 := by decide

theorem unstable_wrap_clearing (a b : Nat) :
    a * (b + b) = a * b + a * b := by
  exact Nat.mul_add a b b

theorem long_middle_nonnegative (m j : Nat) (h : 2*j ≤ m) :
    m - 2*j + 2*j = m := Nat.sub_add_cancel h

end BGS.NativeMixedReturnFiniteGuard
