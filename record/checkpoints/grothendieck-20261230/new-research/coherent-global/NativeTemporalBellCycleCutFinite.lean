import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

namespace Bgs.NativeTemporalBellCycleCutFinite

/-- Indicator for an edge crossing the two colors of a cut. -/
def crossing (a b : Bool) : ℕ := if a = b then 0 else 1

def walkCrossings (a : Bool) (xs : List Bool) (z : Bool) : ℕ :=
  match xs with
  | [] => crossing a z
  | b :: ys => crossing a b + walkCrossings b ys z

/-- Open-walk parity is exactly the endpoint color difference. -/
theorem crossingParity (a z : Bool) (xs : List Bool) :
    walkCrossings a xs z % 2 = crossing a z := by
  induction xs generalizing a with
  | nil => cases a <;> cases z <;> decide
  | cons b ys ih =>
    simp only [walkCrossings]
    rw [Nat.add_mod, ih b]
    cases a <;> cases b <;> cases z <;> decide

theorem cycleEven (a : Bool) (xs : List Bool) : walkCrossings a xs a % 2 = 0 := by
  rw [crossingParity]; simp [crossing]

/-- Every crossed link contributes one free label, hence S^e interface labels. -/
theorem interfaceCard (S e : ℕ) : Fintype.card (Fin e → Fin S) = S^e := by simp

/-- If the interface is fixed and then summed, every two-shore coefficient
    flattening is an ordinary matrix product with rank bounded by interface size. -/
theorem calendarCutRank {L R : Type*} [Fintype L] [Fintype R]
    (S e : ℕ) (A : Matrix L (Fin e → Fin S) ℚ) (B : Matrix (Fin e → Fin S) R ℚ) :
    (A*B).rank ≤ S^e := by
  calc
    (A*B).rank ≤ A.rank := Matrix.rank_mul_le_left A B
    _ ≤ Fintype.card (Fin e → Fin S) := Matrix.rank_le_card_width A
    _ = S^e := interfaceCard S e

/-- The selected boundary-internal pair cancels in the true chronological order. -/
theorem boundaryPair {n : Type*} [Fintype n] [DecidableEq n] {R : Type*} [Semiring R]
    (W A B : Matrix n n R) (h : B*A = 1) : (W*B)*A = W := by
  rw [Matrix.mul_assoc, h, Matrix.mul_one]

/-- Each normalized internal Bell edge derives its factor from a free index.
    Here the exact unnormalized matrix-unit contraction has N diagonal indices. -/
theorem freeIndexCount (N : ℕ) : (∑ i : Fin N, ∑ j : Fin N, if i = j then (1:ℕ) else 0) = N := by
  simp

/-- The probability exponent is the crossing count plus two external dimensions. -/
theorem singleCutScale (N e : ℕ) : N^e*N^2 = N^(e+2) := by rw [pow_add]

/-- The doubled HS cost has the squared Schmidt-count exponent. -/
theorem doubledCutCount (N e : ℕ) : (N^e)^2 = N^(2*e) := by
  calc
    (N^e)^2 = N^(e*2) := (pow_mul N e 2).symm
    _ = N^(2*e) := by rw [Nat.mul_comm e 2]

end Bgs.NativeTemporalBellCycleCutFinite
#print axioms Bgs.NativeTemporalBellCycleCutFinite.crossingParity
#print axioms Bgs.NativeTemporalBellCycleCutFinite.cycleEven
#print axioms Bgs.NativeTemporalBellCycleCutFinite.interfaceCard
#print axioms Bgs.NativeTemporalBellCycleCutFinite.calendarCutRank
#print axioms Bgs.NativeTemporalBellCycleCutFinite.boundaryPair
#print axioms Bgs.NativeTemporalBellCycleCutFinite.freeIndexCount
#print axioms Bgs.NativeTemporalBellCycleCutFinite.singleCutScale
#print axioms Bgs.NativeTemporalBellCycleCutFinite.doubledCutCount
