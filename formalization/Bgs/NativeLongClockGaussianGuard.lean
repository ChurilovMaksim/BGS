import Lean
namespace BGS.NativeLongClockGaussianGuard

theorem blockSquareBudget (h r : Nat) (hr : r ≤ h) :
    r * r ≤ h * r := Nat.mul_le_mul_right r hr

theorem ceilWidthBudget (h m p : Nat) (hm : h ≤ m) (hp : p * h ≤ m + h) :
    p * h ≤ 2 * m := by omega

theorem remainderRatio (b : Nat) : 3 * b = 4 * b - b := by omega

end BGS.NativeLongClockGaussianGuard
