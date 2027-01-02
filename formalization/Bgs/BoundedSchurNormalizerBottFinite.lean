import Std

namespace Bgs.BoundedSchurNormalizerBottFinite

-- A finite integer seam kernel, not a formalization of representation theory,
-- Cayley interlacing, or semiclassical winding estimates.

def isum (xs : List Int) : Int := xs.foldr (· + ·) 0

def costly (b : List Bool) : Nat := b.count true

def boundedEdits (K : Nat) : List Int → List Bool → Prop
  | [], [] => True
  | x :: xs, t :: ts =>
    (if t then -Int.ofNat K ≤ x ∧ x ≤ Int.ofNat K else x = 0) ∧
      boundedEdits K xs ts
  | _, _ => False

theorem boundedEdits_sum (K : Nat) (xs : List Int) (ts : List Bool)
    (h : boundedEdits K xs ts) :
    -(Int.ofNat K * Int.ofNat (costly ts)) ≤ isum xs ∧
      isum xs ≤ Int.ofNat K * Int.ofNat (costly ts) := by
  induction xs generalizing ts with
  | nil =>
    cases ts with
    | nil => simp [isum, costly]
    | cons t ts => simp [boundedEdits] at h
  | cons x xs ih =>
    cases ts with
    | nil => simp [boundedEdits] at h
    | cons t ts =>
      cases t with
      | false =>
        simp [boundedEdits] at h
        have z := ih ts h.2
        simpa [isum, costly, h.1] using z
      | true =>
        simp [boundedEdits] at h
        have z := ih ts h.2
        simp [isum, costly, Int.natCast_add, Int.mul_add] at *
        omega

-- For signed-degree-zero weights the common scalar shift cancels exactly.
theorem balanced_scalar_shift (w s q : Int) (h : q = 0) :
    w + q * s = w := by simp [h]

-- On the nonzero-charge lattice, a positive clock strictly below half
-- a positive lattice step is separated from every lattice multiple.
theorem positive_clock_lattice_separation (step m b : Int)
    (hs : 0 < step) (hm : 0 ≤ m) (hsmall : 2*m ≤ step) :
    m ≤ Int.natAbs (step*b - m) := by
  by_cases hb : b ≤ 0
  · have ht : step*b ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hb
    have hs' : step*b - m ≤ 0 := by omega
    have he := Int.natAbs_of_nonneg (show 0 ≤ -(step*b-m) by omega)
    rw [Int.natAbs_neg] at he
    omega
  · have hb' : 1 ≤ b := by omega
    have ht := Int.mul_le_mul_of_nonneg_left hb' (show 0 ≤ step by omega)
    have hp : 0 ≤ step*b - m := by omega
    have he := Int.natAbs_of_nonneg hp
    omega

-- Two partitions with disjoint rank repair have a total budget that
-- bounds a sum of local wrap and exceptional contributions.
theorem rank_budget_add (r1 r2 b C a g : Nat)
    (h1 : a ≤ C * (r1+r2)) (h2 : g ≤ b) :
    a + g ≤ (C+1) * (r1+r2+b) := by
  have h3 : C * (r1+r2) ≤ C * (r1+r2+b) :=
    Nat.mul_le_mul_left C (Nat.le_add_right _ _)
  simp [Nat.add_mul]
  omega

end Bgs.BoundedSchurNormalizerBottFinite
