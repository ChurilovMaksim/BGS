import Lean

/-!
Finite algebraic guards for a whole-step projected transfer.
Names W and W' denote two-sided inverses. No norm or asymptotic
statement is formalized.
-/
namespace Bgs.NativePinnedKilledConeGuard

variable {R : Type u} [Lean.Grind.Ring R]

def transferPow (H : R) : Nat → R
  | 0 => 1
  | n+1 => H * transferPow H n

theorem transferPow_succ_right (H : R) (n : Nat) :
    transferPow H (n+1) = transferPow H n * H := by
  induction n with
  | zero => simp [transferPow]; grind
  | succ n ih =>
    change H * transferPow H (n+1) = (H * transferPow H n) * H
    rw [ih]
    simp [Lean.Grind.Semiring.mul_assoc]

theorem wholeStepIntertwine (Q W W' V : R)
    (hWW : W' * W = 1) (hQW : Q * W = W * Q) :
    (Q * (W * V * W') * Q) * W = W * (Q * V * Q) := by
  calc
    _ = Q * (W * V * (W' * (Q * W))) := by simp [Lean.Grind.Semiring.mul_assoc]
    _ = Q * (W * V * ((W' * W) * Q)) := by rw [hQW]; simp [Lean.Grind.Semiring.mul_assoc]
    _ = W * (Q * V * Q) := by rw [hWW]; simp [← Lean.Grind.Semiring.mul_assoc, hQW]; grind

theorem outputCap (Q W' S E : R)
    (hQW' : W' * Q = Q * W') (hE : E * Q = E) :
    E * W' * (Q * S * Q) = E * W' * S * Q := by
  calc
    _ = (E * (W' * Q)) * S * Q := by simp [Lean.Grind.Semiring.mul_assoc]
    _ = _ := by rw [hQW']; simp [← Lean.Grind.Semiring.mul_assoc, hE]

theorem inputCap (Q W S E : R)
    (hQW : Q * W = W * Q) (hE : Q * E = E) :
    (Q * S * Q) * W * E = Q * S * (W * E) := by
  calc
    _ = Q * S * ((Q * W) * E) := by simp [Lean.Grind.Semiring.mul_assoc]
    _ = _ := by rw [hQW]; simp [Lean.Grind.Semiring.mul_assoc, hE]

theorem wholeStepPower (K H W : R) (h : K * W = W * H) (n : Nat) :
    transferPow K n * W = W * transferPow H n := by
  induction n with
  | zero => simp [transferPow]; grind
  | succ n ih =>
    calc
      _ = K * (transferPow K n * W) := by simp [transferPow, Lean.Grind.Semiring.mul_assoc]
      _ = (K * W) * transferPow H n := by rw [ih, Lean.Grind.Semiring.mul_assoc]
      _ = _ := by rw [h]; simp [transferPow, Lean.Grind.Semiring.mul_assoc]

theorem endCaps (K H W W' E : R) (hWW : W' * W = 1)
    (h : K * W = W * H) (n : Nat) :
    (E * W' * K) * transferPow K n * (K * W * E) =
      E * transferPow H (n+2) * E := by
  have hp := wholeStepPower K H W h (n+2)
  have he : transferPow K (n+2) = K * (transferPow K n * K) := by
    change K * transferPow K (n+1) = _
    rw [transferPow_succ_right]
  calc
    _ = E * (W' * (transferPow K (n+2) * W)) * E := by
      rw [he]; simp [Lean.Grind.Semiring.mul_assoc]
    _ = _ := by rw [hp, ← Lean.Grind.Semiring.mul_assoc W' W, hWW]; grind
end Bgs.NativePinnedKilledConeGuard
