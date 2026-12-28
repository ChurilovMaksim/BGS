/-
Kernel-only algebra for the native far force hit process: sparse dependence
and signed full-record inversion, not an analytic proof of the limit.
-/
import Std

namespace Bgs.NativeNegativeForceHitProcessFinite

def orbit {α : Type} (T : α → α) : Nat → α → List α
 | 0, _ => []
 | n+1, x => x :: orbit T n (T x)

def occurrences {α : Type} (b : α → Bool) : List α → Nat
 | [] => 0
 | x :: xs => (if b x then 1 else 0)+occurrences b xs

/-- An invariant nonzero witness occupies its *whole* shift orbit list.
For a true cycle of order n the list has distinct positions, so no relation
on fewer than n rows can contain one of its nonzero values. -/
theorem wholeShiftCycle {α : Type} (T : α → α) (b : α → Bool)
    (inv : ∀ x, b (T x) = b x) (n : Nat) (x : α) (hx : b x = true) :
    occurrences b (orbit T n x) = n := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    have h' : b (T x) = true := (inv x).trans hx
    simp [orbit,occurrences,hx,ih (T x) h',Nat.add_comm]

/-- The nonzero query indicator cannot be invariant and at once supported
on fewer than the order-many sites of that orbit. -/
theorem sparseDependencyVanish {α : Type} (T : α → α) (b : α → Bool)
    (inv : ∀ x, b (T x) = b x) (n : Nat) (x : α)
    (sparse : occurrences b (orbit T n x) < n) : b x = false := by
  cases h : b x with
  | false => rfl
  | true =>
    have t := wholeShiftCycle T b inv n x h
    omega

/-- Signed subset expansion of the full no-hit factor, for arbitrary integer
coefficients (not assuming a positive or normalized underlying measure). -/
def signedChoices : List Int → List Int
 | [] => [1]
 | x :: xs =>
    let b := signedChoices xs
    b ++ b.map (fun v => (-x)*v)

def noHit : List Int → Int
 | [] => 1
 | x :: xs => (1-x)*noHit xs

theorem signedScale (a : Int) (xs : List Int) :
    (xs.map (fun b => a*b)).sum = a*xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [ih,Int.mul_add]

theorem completeSignedExpansion (xs : List Int) :
    (signedChoices xs).sum = noHit xs := by
  induction xs with
  | nil => simp [signedChoices,noHit]
  | cons x xs ih =>
    rw [signedChoices,List.sum_append,signedScale,ih,noHit,Int.sub_mul]
    simp only [Int.neg_mul, Int.one_mul]; omega

/-- A half-order shift has an exact resonance regardless of the curvature
function. Supports the need not to assert the product law for every fixed
individual shift. -/
theorem oppositeHalfShift {α : Type} (T : α → α) (invol : ∀ x, T (T x) = x)
    (c : α → Int) (x : α) :
    (c (T x)-c x)+(c (T (T x))-c (T x))=0 := by
  rw [invol]; omega

end Bgs.NativeNegativeForceHitProcessFinite
