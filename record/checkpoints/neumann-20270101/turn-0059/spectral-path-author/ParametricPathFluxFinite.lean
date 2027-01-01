import Std
/-! Generic finite positive crossing-flux bounds for arbitrary tracked paths/endpoints.
    This is not a formalization of infinite spatial compactness or native pressure. -/
namespace ParametricPathFlux
structure Edge where
  x : Int
  y : Int
  m : Nat
  right : y-x≤m
  left : x-y≤m
def inside (a b x : Int) : Int := if a≤x ∧ x<b then 1 else 0
def crossing (t : Int) (e : Edge) : Int :=
  if e.x-e.m≤t ∧ t≤e.x+e.m then 1 else 0
def delta (a b : Int) (e : Edge) := inside a b e.y-inside a b e.x
def flux (a b : Int) (e : Edge) := crossing a e + crossing b e
theorem singleEdgeUpper (a b : Int) (e : Edge) : delta a b e ≤ flux a b e := by
  have hr := e.right
  have hl := e.left
  unfold delta flux inside crossing
  split <;> split <;> split <;> split <;> omega
theorem singleEdgeLower (a b : Int) (e : Edge) : -flux a b e ≤ delta a b e := by
  have hr := e.right
  have hl := e.left
  unfold delta flux inside crossing
  split <;> split <;> split <;> split <;> omega
def sum (funct : Edge → Int) (ls : List Edge) : Int := (ls.map funct).sum
theorem allEdgesUpper (a b : Int) (ls : List Edge) : sum (delta a b) ls ≤ sum (flux a b) ls := by
  induction ls with
  | nil => simp [sum]
  | cons e t ih =>
    have h := singleEdgeUpper a b e
    simp [sum] at ih ⊢
    omega
theorem allEdgesLower (a b : Int) (ls : List Edge) : -sum (flux a b) ls ≤ sum (delta a b) ls := by
  induction ls with
  | nil => simp [sum]
  | cons e t ih =>
    have h := singleEdgeLower a b e
    simp [sum] at ih ⊢
    omega
def countStart (a b : Int) (ls : List Edge) := sum (fun e => inside a b e.x) ls
def countEnd (a b : Int) (ls : List Edge) := sum (fun e => inside a b e.y) ls
theorem actualCountDifference (a b : Int) (ls : List Edge) :
    countEnd a b ls - countStart a b ls = sum (delta a b) ls := by
  induction ls with
  | nil => simp [countStart,countEnd,sum]
  | cons e t ih =>
    unfold countStart countEnd delta sum at *
    simp at ih ⊢
    omega
theorem fluxControlsTrueCount (a b : Int) (ls : List Edge) :
    -sum (flux a b) ls ≤ countEnd a b ls - countStart a b ls ∧
    countEnd a b ls - countStart a b ls ≤ sum (flux a b) ls := by
  rw [actualCountDifference]
  exact ⟨allEdgesLower a b ls,allEdgesUpper a b ls⟩
theorem distantPathCannotEnterCore (x y m r : Int) (c : x>r+m)
    (d : x-y≤m) : y>r := by omega
theorem pairedCauchyDenominator (u z d : Rat) (h1:u-z ≠ 0) (h2:u+d-z ≠ 0) :
    (1/(u+d-z)-1/(u-z))*(u+d-z)*(u-z) = -d := by
  have a := @Rat.div_mul_cancel 1 (u-z) h1
  have b := @Rat.div_mul_cancel 1 (u+d-z) h2
  grind
#print axioms singleEdgeUpper
#print axioms singleEdgeLower
#print axioms allEdgesUpper
#print axioms allEdgesLower
#print axioms actualCountDifference
#print axioms fluxControlsTrueCount
#print axioms distantPathCannotEnterCore
#print axioms pairedCauchyDenominator
end ParametricPathFlux
