import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Tactic

namespace Bgs.NativeHighCharge
theorem color_splits (m : ℕ) : (2*m).choose m ≤ 4^m := by
  calc
    (2*m).choose m ≤ 2^(2*m) := Nat.choose_le_two_pow _ _
    _ = 4^m := by rw [pow_mul]; norm_num

theorem two_factor_repeat_budget (m : ℕ) : 4^m * 4^m = 16^m := by
  rw [← mul_pow]
  norm_num

theorem support_deficit (s h m : ℕ) (hs : s ≤ 2*h) (hm : h ≤ m) :
    2*(m-h) ≤ 2*m-s := by omega

#print axioms color_splits
#print axioms two_factor_repeat_budget
#print axioms support_deficit
end Bgs.NativeHighCharge
