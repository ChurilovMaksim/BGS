import Lean

/-! Finite indexing and nonnegative-tail arithmetic of the shifted partition
and the Hardy projection diagonal. This file does not formalize the complex
Cauchy identity, determinants, DPP probabilities, or native pressure bounds. -/
namespace NativeSchurCauchyPartitionOccupation

def triangle : Nat → Nat
  | 0 => 0
  | n+1 => triangle n + n

theorem doubled_triangle (n : Nat) : 2*triangle n + n = n*n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [triangle, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega

def shiftedSites : List Nat → List Nat
  | [] => []
  | x :: xs => (x + xs.length) :: shiftedSites xs

theorem shifted_sum (xs : List Nat) :
    (shiftedSites xs).sum = xs.sum + triangle xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [shiftedSites, List.sum_cons, List.length_cons, triangle, ih]
    omega

def weightedSum : Nat → List Nat → Nat
  | _, [] => 0
  | w, x :: xs => w*x + weightedSum (w+1) xs

def tailMass : List Nat → Nat
  | [] => 0
  | _ :: xs => xs.sum + tailMass xs

theorem weighted_shift (xs : List Nat) (w : Nat) :
    weightedSum (w+1) xs = weightedSum w xs + xs.sum := by
  induction xs generalizing w with
  | nil => simp [weightedSum]
  | cons x xs ih =>
    simp only [weightedSum, List.sum_cons]
    rw [ih (w+1), Nat.add_mul, Nat.one_mul]
    omega

theorem count_tail_identity (xs : List Nat) : tailMass xs = weightedSum 0 xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [tailMass, weightedSum, Nat.zero_mul, Nat.zero_add, ih]
    have h := weighted_shift xs 0
    change weightedSum 1 xs = weightedSum 0 xs + xs.sum at h
    omega

theorem defect_size (shape n weighted : Nat)
    (h : weighted = shape + triangle n) :
    2*weighted + n = 2*shape + n*n := by
  have ht := doubled_triangle n
  omega

end NativeSchurCauchyPartitionOccupation
