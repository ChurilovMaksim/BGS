import Lean

/-! Exact finite arithmetic of the refined-label product and weighted
representative counting. The physical moving WKB estimates, actual
hyperbolicity/entropy, tensor trace sewing, and analytic transfer are separate. -/
namespace NativeWeightedTripleAdjacencySewnPair

def weighted (a : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => a*x + weighted a xs

def rectangular : List Nat → List Nat → Nat
  | [], _ => 0
  | x :: xs, ys => weighted x ys + rectangular xs ys

theorem weighted_sum (a : Nat) (xs : List Nat) : weighted a xs = a*xs.sum := by
  induction xs with
  | nil => simp [weighted]
  | cons x xs ih => simp [weighted, ih, Nat.mul_add]

theorem refined_pair_sum (xs ys : List Nat) :
    rectangular xs ys = xs.sum*ys.sum := by
  induction xs with
  | nil => simp [rectangular]
  | cons x xs ih => simp [rectangular, weighted_sum, ih, Nat.add_mul]

theorem triple_product_cap (a b c A B C : Nat)
    (ha : a ≤ A) (hb : b ≤ B) (hc : c ≤ C) :
    a*b*c ≤ A*B*C := by
  exact Nat.mul_le_mul (Nat.mul_le_mul ha hb) hc

theorem representative_sum_cap (xs : List Nat) (bound : Nat)
    (h : ∀ x ∈ xs, x ≤ bound) : xs.sum ≤ xs.length*bound := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx : x ≤ bound := h x (List.Mem.head _)
    have hxs : ∀ y ∈ xs, y ≤ bound := by
      intro y hy
      exact h y (List.Mem.tail x hy)
    have hh := ih hxs
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

end NativeWeightedTripleAdjacencySewnPair
