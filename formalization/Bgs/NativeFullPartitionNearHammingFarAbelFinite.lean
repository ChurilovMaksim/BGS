import Lean

/-! Finite pair-square and complement arithmetic of the sparse-relation
argument. No formalization of physical nuclear cap, Schur partition measures,
radial clock floor, or corrected complex lift is claimed. -/
namespace NativeFullPartitionNearHammingFarAbel

theorem pair_square (a b : Nat) : 2*a*b ≤ a*a+b*b := by
  rcases Nat.le_total a b with h | h
  · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le h
    rw [hd]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
    rw [Nat.mul_comm d a]
    omega
  · obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le h
    rw [hd]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
    rw [Nat.mul_comm d b]
    omega

def pairWeight : List (Nat × Nat) → Nat
  | [] => 0
  | p :: ps => 2*p.1*p.2 + pairWeight ps

def squareBudget : List (Nat × Nat) → Nat
  | [] => 0
  | p :: ps => p.1*p.1 + p.2*p.2 + squareBudget ps

theorem sparse_square_control (ps : List (Nat × Nat)) :
    pairWeight ps ≤ squareBudget ps := by
  induction ps with
  | nil => decide
  | cons p ps ih =>
    have h := pair_square p.1 p.2
    simp only [pairWeight, squareBudget]
    omega

theorem far_complement (total near low floor errN errL : Int)
    (ht : floor ≤ total) (hn : near ≤ errN) (hl : low ≤ errL) :
    floor-errN-errL ≤ total-near-low := by omega

theorem coherence_floor (full trace amp floor : Nat)
    (h : full = amp*trace) (hf : floor ≤ full) :
    floor ≤ amp*trace := by omega

end NativeFullPartitionNearHammingFarAbel
