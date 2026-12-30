import Lean

/-! Finite insertion-count and rectangular expansion arithmetic for the
outer-band trace estimate. No formalization of complex spectral kernels,
Schur Cauchy, Fredholm determinants, or infinite analytic limits is claimed. -/
namespace NativeFullAbelSchurPartitionTransfer

def wordCounts : Nat → Nat × Nat × Nat
  | 0 => (1,0,0)
  | n+1 =>
      let (z,o,r) := wordCounts n
      (z,o+z,2*r+o)

theorem zero_and_one_counts (n : Nat) :
    (wordCounts n).1 = 1 ∧ (wordCounts n).2.1 = n := by
  induction n with
  | zero => decide
  | succ n ih =>
    obtain ⟨hz,ho⟩ := ih
    simp [wordCounts, hz, ho]

theorem total_word_count (n : Nat) :
    (wordCounts n).1+(wordCounts n).2.1+(wordCounts n).2.2 = 2^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rcases h : wordCounts n with ⟨z,o,r⟩
    rw [h] at ih
    simp only [wordCounts, h, Nat.pow_succ]
    simp at ih
    omega

def weightedSum (a : Int) : List Int → Int
  | [] => 0
  | x :: xs => a*x + weightedSum a xs

def rectangular : List Int → List Int → Int
  | [], _ => 0
  | x :: xs, ys => weightedSum x ys + rectangular xs ys

theorem weighted_sum_identity (a : Int) (xs : List Int) :
    weightedSum a xs = a*xs.sum := by
  induction xs with
  | nil => simp [weightedSum]
  | cons x xs ih => simp [weightedSum, ih, Int.mul_add]

theorem rectangular_product (xs ys : List Int) :
    rectangular xs ys = xs.sum*ys.sum := by
  induction xs with
  | nil => simp [rectangular]
  | cons x xs ih => simp [rectangular, weighted_sum_identity, ih, Int.add_mul]

end NativeFullAbelSchurPartitionTransfer
