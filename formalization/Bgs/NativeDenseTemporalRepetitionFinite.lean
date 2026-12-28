import Std
/-! Finite combinatorial kernels of TRACE2063.
The analytic one-tape and two-tape quantum character gaps, tensor operator norm
identities, and signed asymptotic trace estimates are not formalized here. -/
namespace Bgs.NativeDenseTemporalRepetitionFinite

/-- A sector fixed by a transitive cyclic seam is constant: the seam's
ordinary adjacent equalities already force every tape flag to agree. -/
theorem constantSector (f : Nat → Bool) (r : Nat)
    (h : ∀ i, i+1 < r → f (i+1) = f i) :
    ∀ i, i < r → f i = f 0 := by
  intro i
  induction i with
  | zero => intro _; rfl
  | succ i ih =>
      intro hi
      have hprev : i < r := by omega
      exact (h i hi).trans (ih hprev)

def bit (a : Bool) : Nat := if a then 1 else 0

def badCount : List Bool → Nat
  | [] => 0
  | a :: xs => bit a + badCount xs

def badEdges : List Bool → Nat
  | a :: b :: xs => bit (a || b) + badEdges (b :: xs)
  | _ => 0

theorem bitOr (a b : Bool) : bit (a || b) ≤ bit a + bit b := by
  cases a <;> cases b <;> decide

/-- Each defect can spoil at most two internal neighboring edges.
The strengthened endpoint budget makes the finite induction exact. -/
theorem edgeLossStrong (xs : List Bool) :
    badEdges xs + bit (xs.headD false) ≤ 2 * badCount xs := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
      cases xs with
      | nil => cases a <;> decide
      | cons b ys =>
          have hab := bitOr a b
          simp only [badEdges, badCount, List.headD_cons, Nat.add_assoc] at ih ⊢
          omega

theorem edgeLoss (xs : List Bool) :
    badEdges xs ≤ 2 * badCount xs := by
  have h := edgeLossStrong xs
  omega

/-- At least one third as many disjoint pairs as tapes, for every
repetition count r≥2, independent of dimension. -/
theorem pairCount (r : Nat) (hr : 2 ≤ r) : r ≤ 3*(r/2) := by omega

def indicator (a : Bool) : Int := if a then 1 else 0

/-- Bad-date completion is exactly identity minus the good projector
at the scalar indicator level; no multiplicities are introduced. -/
theorem complementIndicator (a : Bool) :
    indicator (!a) = 1 - indicator a := by
  cases a <;> decide

/-- Affine common-label choices force every pair's fixed difference. -/
theorem affinePair (x b c n : Int) :
    (x+b-(x+c)) % n = (b-c) % n := by
  congr 1
  omega

end Bgs.NativeDenseTemporalRepetitionFinite
#print axioms Bgs.NativeDenseTemporalRepetitionFinite.constantSector
#print axioms Bgs.NativeDenseTemporalRepetitionFinite.edgeLoss
#print axioms Bgs.NativeDenseTemporalRepetitionFinite.pairCount
#print axioms Bgs.NativeDenseTemporalRepetitionFinite.complementIndicator
#print axioms Bgs.NativeDenseTemporalRepetitionFinite.affinePair
