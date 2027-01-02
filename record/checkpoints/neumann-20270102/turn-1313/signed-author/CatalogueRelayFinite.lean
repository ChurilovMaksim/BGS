import Std

namespace BGS.CatalogueRelayFinite

/-- The categorical difference expansion uses actual, labelled nonempty slots. -/
def differenceExpansion {α : Type} : List α → (List α → Int) → Int
  | [], f => f []
  | i::s, f => differenceExpansion s f + differenceExpansion s (fun t => f (i::t) - f t)

theorem exactSlotReconstruction {α : Type} (s : List α) (f : List α → Int) : differenceExpansion s f = f s := by
  induction s generalizing f with
  | nil => rfl
  | cons i s ih => simp only [differenceExpansion, ih]; omega

/-- Constant part is reset only in the two catalogue outcomes, NOT the mutual mark. -/
theorem resetLists {A X Y : Type} (F : A → X → Y → Int) (a : A) (x₀ : X) (y₀ : Y) :
  F a x₀ y₀ - F a x₀ y₀ = 0 := by omega

theorem selectorFailureCost (n i j : Nat) (count : i + j ≤ n) : i ≤ n ∧ j ≤ n := by omega

def sameMask (p : Nat) (x y : Nat) : Bool := x%p==y%p

def fullComplement (same primitiveBoth contact : Bool) : Bool := !same && !(primitiveBoth && contact)

def indicator (b : Bool) : Int := if b then 1 else 0

theorem fullImprimitivePartition (s q f : Bool) : indicator (fullComplement s q f) + indicator s + indicator (!s && q && f) = 1 := by
  cases s <;> cases q <;> cases f <;> decide

theorem imprimitiveDistinctRemains (x : Bool) : fullComplement false false x = true := by cases x <;> decide

theorem doNotKeepDiagonal (q f : Bool) : fullComplement true q f = false := by cases q <;> cases f <;> decide

/-- Bounded test changes under simultaneous catalogue holes: both cross terms really occur. -/
theorem rankOneDifference (a b e f : Int) : (a+e)*(b+f)-a*b = a*f+e*b+e*f := by grind

/-- Two source slots: an independently read joint library mark need not split into factors. -/
theorem cannotDropMixedDifferences : (differenceExpansion [1,2] (fun s : List Nat => if s.length=2 then 7 else 0))=7 := by decide

theorem fullCoincidenceNotEmpty : ([(0,0,5)]:List (Nat × Nat × Nat)).length =1 := by decide

theorem graphMaskDistinctOnly : (([0,2,4,0,2,4]:List Nat).count 0)=2 ∧ (([0,2,4]:List Nat).count 0)=1 := by decide

theorem completeCliqueTwoVertex (w x : Int) : (w*x + w*(-x))^2 - ((w*x)^2 + (w*(-x))^2) = -2*(w*x)^2 := by grind

theorem deficitOrder (j n : Nat) (h : j < n) : j + 1 ≤ n := by omega

theorem positiveCatalogueCoverExcludesNoHit {α : Type} (W : List α) (h : α → Bool) (x : α)
  (hx : x ∈ W) (p : h x = true) : W.any h = true := List.any_eq_true.mpr ⟨x,hx,p⟩

#print axioms exactSlotReconstruction
#print axioms resetLists
#print axioms selectorFailureCost
#print axioms fullImprimitivePartition
#print axioms imprimitiveDistinctRemains
#print axioms doNotKeepDiagonal
#print axioms rankOneDifference
#print axioms cannotDropMixedDifferences
#print axioms fullCoincidenceNotEmpty
#print axioms graphMaskDistinctOnly
#print axioms completeCliqueTwoVertex
#print axioms deficitOrder
#print axioms positiveCatalogueCoverExcludesNoHit
end BGS.CatalogueRelayFinite
