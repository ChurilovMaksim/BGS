import Lean

/-!
Finite algebra for the mixed Hessian test. No dynamics, analytic
factorization criterion, oscillatory bounds or sparsity limit.
-/
namespace Bgs.NativePinnedCriticalSparsityGuard

open Lean.Grind

variable {R : Type} [CommRing R]

theorem deck (a b c : R) (h : a*a - b*c = 1) :
    a*b + b*(-a) = 0 ∧ c*b + a*(-a) = -1 := by grind

/-- At index n return (q_{n+1}, q_{n+1} − q_n), q₀ = 0 and q₁ = 1. -/
def state (t : R) : Nat → R × R
  | 0 => (1, 1)
  | n+1 =>
    let z := state t n
    let δ := z.2 + (t - 2)*z.1
    (z.1 + δ, δ)

/-- The top row of [[a,b],[c,d]] raised to the power n+1. -/
def top (a b c d : R) : Nat → R × R
  | 0 => (a, b)
  | n+1 =>
    let z := top a b c d n
    (z.1*a + z.2*c, z.1*b + z.2*d)

theorem topFormula (a b c d : R) (h : a*d - b*c = 1) (n : Nat) :
    top a b c d n =
    let z := state (a+d) n
    (a*z.1 - z.1 + z.2, b*z.1) := by
  induction n with
  | zero =>
    simp only [top, state]
    exact Prod.ext (by dsimp; grind) (by dsimp; grind)
  | succ n ih =>
    have hh := congrArg (fun u : R => u * (state (a+d) n).1) h
    rw [top, ih, state]
    exact Prod.ext (by dsimp; grind) (by dsimp; grind)

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

theorem positive {t : R} (ht : 2 < t) (n : Nat) :
    0 < (state t n).1 ∧ 0 < (state t n).2 := by
  induction n with
  | zero => simp only [state]; grind
  | succ n ih =>
    have hh := OrderedRing.mul_pos (show 0 < t-2 by grind) ih.1
    rw [state]
    dsimp
    grind

theorem strict {t u : R} (ht : 2 < t) (hu : t < u) (n : Nat) :
    (state t (n+1)).1 < (state u (n+1)).1 ∧
    (state t (n+1)).2 < (state u (n+1)).2 := by
  induction n with
  | zero => simp only [state]; grind
  | succ n ih =>
    have h₁ := OrderedRing.mul_lt_mul_of_pos_right (show t-2 < u-2 by grind)
      (positive ht (n+1)).1
    have h₂ := OrderedRing.mul_lt_mul_of_pos_left ih.1 (show 0 < u-2 by grind)
    simp only [state] at h₁ h₂ ih ⊢
    grind

/-- Equal negative upper right but ordered traces: the upper-right
entries of the powers are strictly ordered in reverse for j = n+2. -/
theorem strictTop {a b c d A C D : R}
    (h : a*d - b*c = 1) (H : A*D - b*C = 1) (hb : b < 0)
    (ht : 2 < a+d) (hu : a+d < A+D) (n : Nat) :
    (top A b C D (n+1)).2 < (top a b c d (n+1)).2 := by
  have hh := OrderedRing.mul_lt_mul_of_pos_left (strict ht hu n).1
    (show 0 < -b by grind)
  rw [topFormula _ _ _ _ H, topFormula _ _ _ _ h]
  dsimp
  grind

/-- Two lower shears after the physical linear matrix. -/
theorem shearedTop {v w : R} (hv : v < w) (hw : w < 1) (n : Nat) :
    (top 3 (-4) (3*v-2) (3-4*v) (n+1)).2 <
    (top 3 (-4) (3*w-2) (3-4*w) (n+1)).2 := by
  apply strictTop <;> grind

end Bgs.NativePinnedCriticalSparsityGuard
