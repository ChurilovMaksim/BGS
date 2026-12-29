import Lean

/-! Discrete arithmetic kernel for weighted radial reflection entropy.
Not a formalization of OPUC orthogonality, Toeplitz determinants, analytic
pressure, complex reflection recursions, or limiting radial estimates. -/
namespace NativeReciprocalSchurRadialCollar

def weightedFrom : Nat → List Nat → Nat
  | _, [] => 0
  | w, x :: xs => w*x + weightedFrom (w+1) xs

def suffixCost : List Nat → Nat
  | [] => 0
  | x :: xs => (x :: xs).sum + suffixCost xs

theorem weighted_shift (xs : List Nat) (w : Nat) :
    weightedFrom (w+1) xs = weightedFrom w xs + xs.sum := by
  induction xs generalizing w with
  | nil => simp [weightedFrom]
  | cons x xs ih =>
    simp only [weightedFrom, List.sum_cons]
    rw [ih (w+1)]
    rw [Nat.add_mul, Nat.one_mul]
    omega

theorem suffix_weight_identity (xs : List Nat) :
    suffixCost xs = weightedFrom 1 xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [suffixCost, weightedFrom, List.sum_cons, Nat.one_mul, ih]
    rw [show (1+1 : Nat) = 2 by decide]
    have h := weighted_shift xs 1
    change weightedFrom 2 xs = weightedFrom 1 xs + xs.sum at h
    omega

theorem collar_split (deep collar clock : Nat) :
    deep + collar + clock - clock = deep + collar := by omega

theorem small_collar (deep collar err : Nat) (h : collar ≤ err) :
    deep ≤ deep + collar ∧ deep + collar ≤ deep + err := by omega

end NativeReciprocalSchurRadialCollar
