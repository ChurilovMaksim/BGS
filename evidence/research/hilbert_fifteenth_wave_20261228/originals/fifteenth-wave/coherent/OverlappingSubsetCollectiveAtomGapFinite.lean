import Std

/-! Narrow group-word and finite-membership kernels for the simultaneous
subset-total monitor atom gap. Does not formalize Haar integration, the
native semiclassical logarithmic gap, finite-rank Gram estimates or BGS. -/
namespace Bgs.OverlappingSubsetCollectiveAtomGapFinite

def selectAction {α : Type} (b : Bool) (f : α → α) : α → α :=
  if b then f else id

/-- Coordinate action of the exact four-letter commutator is confined to
intersection of the two subset membership bits. -/
theorem intersectionComm {α : Type} (b c : Bool) (u v ui vi : α → α)
    (hu : ∀ x, u (ui x)=x) (hv : ∀ x, v (vi x)=x) (x : α) :
    selectAction b u (selectAction c v (selectAction b ui (selectAction c vi x))) =
      selectAction (b && c) (fun y=>u (v (ui (vi y)))) x := by
  cases b <;> cases c <;> simp [selectAction, hu, hv]

/-- An action on a subset times inverse action on its intersection gives
exactly the subset difference action. -/
theorem differenceAction {α : Type} (b c : Bool) (u ui : α → α)
    (hu : ∀ x, u (ui x)=x) (x : α) :
    selectAction b u (selectAction (b && c) ui x) =
      selectAction (b && !c) u x := by
  cases b <;> cases c <;> simp [selectAction, hu]

/-- Intersecting or subtracting one original subset only multiplies an
existing positive word-length budget by at most five. -/
theorem wordLengthStep (L : Nat) (h : 1≤L) :
    2*L+2≤5*L ∧ 3*L+2≤5*L := by omega

/-- Uniform movement budget of a word is linear in its length (nonnegative
integer shadow of telescoping triangle). -/
theorem wordMovementBudget (xs : List Nat) (e : Nat) (h : ∀ x ∈ xs, x≤e) :
    xs.sum≤xs.length*e := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x ∈ as, x≤e := by
      intro x hx; exact h x (by simp [hx])
    have hh := Nat.add_le_add ha (ih ht)
    simpa [Nat.succ_mul, Nat.add_comm] using hh

/-- Same membership bits before and after refining by an additional row. -/
def sameMembership {α : Type} (F : List (α → Bool)) (x y : α) : Prop :=
  ∀ s ∈ F, s x=s y

theorem membershipRefinement {α : Type} (F : List (α → Bool)) (s : α → Bool) (x y : α) :
    sameMembership (s::F) x y ↔ s x=s y ∧ sameMembership F x y := by
  simp [sameMembership]

/-- Preserving every membership bit means mapping each tape into its atom. -/
theorem preservedAtom {α : Type} (F : List (α → Bool)) (p : α → α)
    (h : ∀ s ∈ F, ∀ i, s i=s (p i)) : ∀ i, sameMembership F i (p i) := by
  intro i s hs; exact h s hs i

/-- A singleton membership atom forces any atom-preserving bijection to
fix that index, ruling out derangements on the traceless tensor space. -/
theorem singletonFixed {α : Type} (F : List (α → Bool)) (p : α → α) (i : α)
    (h : ∀ j, sameMembership F i j → j=i)
    (hp : sameMembership F i (p i)) : p i=i := h (p i) hp

/-- An original subset row conflicting with a newly imposed opposite-pair
zero row has empty success set. -/
theorem conflictingRow (a x : Nat) (ha : a≠0) : ¬ (x=a ∧ x=0) := by
  intro h; exact ha (h.1.symm.trans h.2)

/-- Squared loss domination when a refined loss bounds each larger loss
and the latter's distance-to-invariant estimate is supplied. -/
theorem nestedDistance (L base dist : Nat) (hbase : base≤3*L) (hd : dist≤base) :
    dist≤3*L := Nat.le_trans hd hbase

end Bgs.OverlappingSubsetCollectiveAtomGapFinite
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.intersectionComm
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.differenceAction
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.wordLengthStep
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.wordMovementBudget
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.membershipRefinement
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.preservedAtom
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.singletonFixed
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.conflictingRow
#print axioms Bgs.OverlappingSubsetCollectiveAtomGapFinite.nestedDistance
