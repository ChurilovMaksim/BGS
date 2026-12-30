import Lean

/-! Finite weighted block and increment-splitting arithmetic. This file is
not a formalization of Poisson laws, exponential moments, martingales, native
trace estimates, or asymptotic concentration. -/
namespace NativeSchurPartitionSizeConcentration

def mass : List (Nat × Nat) → Nat
  | [] => 0
  | p :: ps => p.2 + mass ps

def weighted : List (Nat × Nat) → Nat
  | [] => 0
  | p :: ps => p.1*p.2 + weighted ps

theorem weighted_block_cap (xs : List (Nat × Nat)) (B : Nat)
    (h : ∀ p ∈ xs, p.1 ≤ B) : weighted xs ≤ B*mass xs := by
  induction xs with
  | nil => simp [weighted, mass]
  | cons p ps ih =>
    have hp : p.1 ≤ B := h p (List.Mem.head _)
    have hps : ∀ q ∈ ps, q.1 ≤ B := by
      intro q hq
      exact h q (List.Mem.tail p hq)
    have hm := Nat.mul_le_mul_right p.2 hp
    have hh := ih hps
    simp only [weighted, mass, Nat.mul_add]
    omega

theorem weighted_append (xs ys : List (Nat × Nat)) :
    weighted (xs ++ ys) = weighted xs + weighted ys := by
  induction xs with
  | nil => simp [weighted]
  | cons p ps ih =>
    simp only [List.cons_append, weighted, ih, Nat.add_assoc]

theorem increment_split (m u v w : Nat) :
    m*(u+v+w) = m*u+m*v+m*w := by
  simp [Nat.mul_add]

end NativeSchurPartitionSizeConcentration
