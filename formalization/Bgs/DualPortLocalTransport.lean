import Std

/-! Discrete Stieltjes dual norm: arbitrary nonnegative cell weights (e.g. oriented
count deficits times rational cell widths, cleared of denominators) paired with
arbitrary signed slopes bounded on a common rational grid. The constant positive
slope score attains the upper bound. This is the finite algebra of the two-sided
tent extremizer, not a formalization of spectral measure, Haar measure, or limits. -/

namespace Bgs.DualPortLocalTransport

def mass : List (Int × Int) → Int
  | [] => 0
  | x :: xs => x.1 + mass xs

def score : List (Int × Int) → Int
  | [] => 0
  | x :: xs => x.2 * x.1 + score xs

def tentScore (M : Int) : List (Int × Int) → Int
  | [] => 0
  | x :: xs => M * x.1 + tentScore M xs

theorem signedBounds (xs : List (Int × Int)) (M : Int)
    (h : ∀ x ∈ xs, 0 ≤ x.1 ∧ -M ≤ x.2 ∧ x.2 ≤ M) :
    (-M) * mass xs ≤ score xs ∧ score xs ≤ M * mass xs := by
  induction xs with
  | nil => simp [mass, score]
  | cons x xs ih =>
    have h0 := h x List.mem_cons_self
    have ht : ∀ y ∈ xs, 0 ≤ y.1 ∧ -M ≤ y.2 ∧ y.2 ≤ M :=
      fun y hy => h y (List.mem_cons_of_mem x hy)
    have hi := ih ht
    have hl := Int.mul_le_mul_of_nonneg_right h0.2.1 h0.1
    have hu := Int.mul_le_mul_of_nonneg_right h0.2.2 h0.1
    constructor
    · simpa [mass, score, Int.mul_add] using Int.add_le_add hl hi.1
    · simpa [mass, score, Int.mul_add] using Int.add_le_add hu hi.2

theorem tentAttains (xs : List (Int × Int)) (M : Int) :
    tentScore M xs = M * mass xs := by
  induction xs with
  | nil => simp [tentScore, mass]
  | cons x xs ih => simp [tentScore, mass, Int.mul_add, ih]

theorem signedTentDominates (xs : List (Int × Int)) (M : Int)
    (h : ∀ x ∈ xs, 0 ≤ x.1 ∧ -M ≤ x.2 ∧ x.2 ≤ M) :
    -(tentScore M xs) ≤ score xs ∧ score xs ≤ tentScore M xs := by
  simpa [tentAttains, Int.neg_mul] using signedBounds xs M h

end Bgs.DualPortLocalTransport

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.DualPortLocalTransport.signedBounds
#print axioms Bgs.DualPortLocalTransport.tentAttains
#print axioms Bgs.DualPortLocalTransport.signedTentDominates
