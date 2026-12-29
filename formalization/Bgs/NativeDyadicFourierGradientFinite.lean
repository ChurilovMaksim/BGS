import Std
namespace Bgs.NativeDyadicFourierGradientFinite

def weightedSum : Nat → Nat
  | 0 => 0
  | n+1 => 2 * weightedSum n + n + 1

theorem dyadic_sum_exact (n : Nat) :
    weightedSum n + n + 2 = 2 ^ (n + 1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [weightedSum, Nat.pow_succ]
    omega

theorem dyadic_sum_bound (n : Nat) :
    weightedSum n ≤ 2 ^ (n + 1) := by
  have h := dyadic_sum_exact n
  omega
end Bgs.NativeDyadicFourierGradientFinite
