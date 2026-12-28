import Std

/-! Finite algebraic interface for ordered Kraus wires.  This file does not
formalize the Hilbert-space norm properties, actual native TRACE483, or
the complete Lie/analytic spectral-radius theorem of the companion. -/

namespace Bgs.OrderedKrausWireFinite

def excess : Nat → Nat
 | n => n-2

/-- Coarsening two equality classes never reduces middle-occurrence count. -/
theorem merge_excess_monotone (a b : Nat) :
    excess a + excess b ≤ excess (a+b) := by
  simp only [excess]
  omega

def totalExcess : List Nat → Nat
 | [] => 0
 | x :: xs => excess x + totalExcess xs

theorem merge_two_head_classes (a b : Nat) (xs : List Nat) :
    totalExcess (a::b::xs) ≤ totalExcess ((a+b)::xs) := by
  have h := merge_excess_monotone a b
  simp only [totalExcess]
  omega

def lhsProd : List (Nat × Nat) → Nat
 | [] => 1
 | x :: xs => x.1*lhsProd xs

def rhsProd : List (Nat × Nat) → Nat
 | [] => 1
 | x :: xs => x.2*rhsProd xs

/-- Product of finite gate budgets; rational norm bounds after denominator
clearing obey the same arithmetic (actual operator norm lemma is separate). -/
theorem gate_products_mono (xs : List (Nat × Nat))
    (h : ∀ x ∈ xs, x.1≤x.2) : lhsProd xs ≤ rhsProd xs := by
  induction xs with
  | nil => simp [lhsProd,rhsProd]
  | cons p tail ih =>
    have hp : p.1≤p.2 := h p (by simp)
    have ht : ∀ z ∈ tail, z.1≤z.2 := by
      intro z hz
      exact h z (by simp [hz])
    have htail := ih ht
    simp only [lhsProd,rhsProd]
    exact Nat.mul_le_mul hp htail

/-- A fixed triple repeated class contributes exactly one middle occurrence;
pure pair classes contribute zero. -/
theorem triplet_middle_count : excess 3=1 ∧ excess 2=0 ∧ excess 1=0 := by
  decide

/-- Odd-dimensional invariant projection ratio 1/(N+1), denominators
cleared in the two-traceless-factor count. -/
theorem odd_invariant_ratio_cleared (n : Int) :
    (n-1)*(n+1)=n*n-1 := by grind

def signedProduct : List Int → Int
 | [] => 1
 | a :: xs => a*signedProduct xs

/-- Normalized real Hadamard rank-one path products have exactly
unit squared sign; the path denominator is independent of its labels. -/
theorem sign_path_square (xs : List Int) (h : ∀ a ∈ xs, a=1 ∨ a= -1) :
    signedProduct xs*signedProduct xs=1 := by
  induction xs with
  | nil => simp [signedProduct]
  | cons a tail ih =>
    have ha := h a (by simp)
    have ht : ∀ z ∈ tail, z=1 ∨ z= -1 := by
      intro z hz
      exact h z (by simp [hz])
    have hs := ih ht
    rcases ha with ha|ha <;> simp only [signedProduct,ha] <;> grind

/-- Two scalar Kraus gates cancel before a singleton weighted test
but the same signed weights can align them; denominators cleared. -/
theorem weighted_singleton_not_automatic :
    (1:Int)+(-1)=0 ∧ (1:Int)*1+(-1)*(-1)=2 := by decide

end Bgs.OrderedKrausWireFinite

#print axioms Bgs.OrderedKrausWireFinite.merge_excess_monotone
#print axioms Bgs.OrderedKrausWireFinite.merge_two_head_classes
#print axioms Bgs.OrderedKrausWireFinite.gate_products_mono
#print axioms Bgs.OrderedKrausWireFinite.triplet_middle_count
#print axioms Bgs.OrderedKrausWireFinite.odd_invariant_ratio_cleared
#print axioms Bgs.OrderedKrausWireFinite.sign_path_square
#print axioms Bgs.OrderedKrausWireFinite.weighted_singleton_not_automatic
