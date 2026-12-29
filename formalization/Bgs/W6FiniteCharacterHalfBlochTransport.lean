import Lean

/-! Exact finite winding, central-cocycle, deck, and index algebra for native
half-characteristic transport. The quantum matching and Livšic inputs are analytic. -/
namespace Bgs.W6FiniteCharacterHalfBlochTransport

def pullx (a b : Rat) := 3*a+2*b
def pully (a b : Rat) := 4*a+3*b
def symp (a b c d : Rat) := c*b-a*d
def quarterIndex (a b c d : Rat) :=
  (symp a b (pullx a b) (pully a b) + symp c d (a+pullx a b) (b+pully a b))/2

/-- Twice unimodular: these are the two coordinates of the inverse on any winding. -/
theorem inverseWinding (A B : Rat) :
    let a := (A-B)/2
    let b := (-2*A+B)/2
    a-pullx a b = A ∧ b-pully a b = B := by
  simp only [pullx,pully]; grind

theorem windingUnique (a b A B : Rat) (h : a-pullx a b=A) (hh : b-pully a b=B) :
    2*a=A-B ∧ 2*b= -2*A+B := by
  simp [pullx,pully] at h hh
  grind

/-- The cocycle formula uses the ordinary antisymmetric form, not a raw
midpoint phase at half-integral index. -/
theorem cocycleAssociative (a b c d h j : Rat) :
    symp a b c d + symp (a+c) (b+d) h j =
    symp c d h j + symp a b (c+h) (d+j) := by
  simp only [symp];grind

theorem catPreservesForm (a b c d : Rat) :
    symp (pullx a b) (pully a b) (pullx c d) (pully c d) = symp a b c d := by
  simp only [symp,pullx,pully];grind

/-- The sign arises from V1 V0*, not its adjoint. -/
theorem physicalScalarSign (a b c d : Rat) :
    symp a b c d - symp (a+c) (b+d) (pullx a b) (pully a b) =
       -2*quarterIndex a b c d := by
  simp only [quarterIndex,symp,pullx,pully];grind

theorem quarterIndexExpanded (A B c d : Rat) :
    4*quarterIndex (A/2) (B/2) c d =
       B^2-2*A^2+2*((2*A+B)*d-(2*A+2*B)*c) := by
  simp only [quarterIndex,symp,pullx,pully];grind

/-- This is the explicitly noninteger one-quarter-spacing in the physical example. -/
theorem physicalVerticalHalf :
    quarterIndex 0 (1/2) 0 0 = 1/4 ∧
    0-pullx 0 (1/2) = -1 ∧ (1/2)-pully 0 (1/2) = -1 := by
  simp only [quarterIndex,symp,pullx,pully];grind

theorem horizontalHalfComparison :
    quarterIndex (1/2) 0 0 0 = -1/2 := by
  simp only [quarterIndex,symp,pullx,pully];grind

/-- When source and target carry the correct opposite boundaries, both
primitive deck shifts are exactly those returned by the Weyl commutator. -/
theorem deckPhases (a b N : Rat) :
    symp N 0 a b = -N*b ∧ symp 0 N a b=N*a := by simp only [symp];grind

theorem equalCoverBalance (positive negative fixed : Int) (h : positive+negative=fixed)
    (hh : 2*positive=fixed) : positive=negative := by omega

theorem evenRepeatHasNoSign (s : Int) (h : s=1 ∨ s= -1) : s*s=1 := by
  rcases h with h | h <;> subst s <;> decide

theorem evenRepeatSubtraction (oddRepeatSigned evenRepeatCount : Int)
    (h : oddRepeatSigned+evenRepeatCount=0) :
    oddRepeatSigned= -evenRepeatCount := by omega

/-- An elementary transport gap cannot be erased by a vanishing adjacent cost. -/
theorem transportGapTransfer (measured other bridge floor : Rat)
    (h : floor≤measured) (hh : measured≤other+bridge) : floor-bridge≤other := by grind

end Bgs.W6FiniteCharacterHalfBlochTransport
