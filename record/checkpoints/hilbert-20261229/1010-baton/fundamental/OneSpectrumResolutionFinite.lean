import Std
/-! Discrete and exact kernels of the spectral record resolution bound.
The Sine count asymptotic, determinant process, compactness and real
unitary flow are analytic mathematics, not assumptions of these kernels. -/
namespace Bgs.OneSpectrumResolutionFinite

/-- After matching sorted records within h in an integer grid, all gaps
anchored at the first label match within 2h: translation is removed. -/
theorem anchoredTube (x y : Nat → Int) (k : Nat) (h : Int) (hk : 0 < k)
    (close : ∀ i, i < k → -h ≤ x i - y i ∧ x i - y i ≤ h)
    (j : Nat) (hj : j < k) :
    -(2*h) ≤ (x j-x 0)-(y j-y 0) ∧ (x j-x 0)-(y j-y 0) ≤ 2*h := by
  have hb := close 0 hk
  have hp := close j hj
  omega

/-- An additional h-net along the template curve thickens the tube to 3h. -/
theorem movingTube (x y c h : Int) (hxy : -(2*h) ≤ x-y ∧ x-y ≤ 2*h)
    (hyc : -h ≤ y-c ∧ y-c ≤ h) :
    -(3*h) ≤ x-c ∧ x-c ≤ 3*h := by omega

/-- The selected control increment between two clock-ordered labels is
forward and bounded after a common shift costing twice the deviation. -/
theorem positiveRelay (x y i d : Int) (hx : -d ≤ x-i ∧ x-i ≤ d)
    (hy : -d ≤ y-i ∧ y-i ≤ d) :
    0 ≤ (y+2*d)-x ∧ (y+2*d)-x ≤ 4*d := by omega

/-- For a determinant monomial, balance of row and column colors forces
the total crossing number to be even. A nonconstant monomial has at least
two crossed entries, explaining the quadratic (not linear) mixing factor. -/
def rowOn : List (Bool × Bool) → Nat
 | [] => 0
 | (x,_)::xs => (if x then 1 else 0)+rowOn xs
def colOn : List (Bool × Bool) → Nat
 | [] => 0
 | (_,y)::xs => (if y then 1 else 0)+colOn xs
def up : List (Bool × Bool) → Nat
 | [] => 0
 | (x,y)::xs => (if (!x && y) then 1 else 0)+up xs
def down : List (Bool × Bool) → Nat
 | [] => 0
 | (x,y)::xs => (if (x && !y) then 1 else 0)+down xs

theorem colorFlow (l : List (Bool × Bool)) :
    rowOn l+up l=colOn l+down l := by
  induction l with
  | nil => rfl
  | cons xy ys ih =>
    rcases xy with ⟨x,y⟩
    cases x <;> cases y <;> simp [rowOn,colOn,up,down] <;> omega

theorem crossingDegree (l : List (Bool × Bool)) (h : rowOn l=colOn l) :
    up l+down l=2*up l ∧ (up l+down l=0 ∨ 2≤up l+down l) := by
  have hflow := colorFlow l
  omega

/-- Counting pairs of independent index choices that lie in the same class. -/
def numPairs {α : Type} : List (List α) → Nat
 | [] => 0
 | l::ls => (l.flatMap (fun _ => l)).length + numPairs ls
def squareCounts {α : Type} : List (List α) → Nat
 | [] => 0
 | l::ls => l.length*l.length + squareCounts ls

theorem rectangularPairs {α β : Type} (x : List α) (y : List β) :
    (x.flatMap (fun _ => y)).length=x.length*y.length := by
  induction x with
  | nil => simp
  | cons a xs ih =>
    simp [List.flatMap_cons, ih, Nat.succ_mul, Nat.add_comm]

theorem sameCategoryIdentity {α : Type} (l : List (List α)) :
    numPairs l=squareCounts l := by
  induction l with
  | nil => rfl
  | cons x xs ih => simp only [numPairs,squareCounts,rectangularPairs,ih]

/-- Exact error kernel for the adaptive metric matching: with a common
denominator, the matched cost is at most the target-cell envelope. -/
def dot : List (Nat × Nat) → Nat
 | [] => 0
 | (x,y)::xs => x*y+dot xs
inductive PairLE : List Nat → List Nat → Prop
 | nil : PairLE [] []
 | cons {x y : Nat} {xs ys : List Nat} (h : x≤y) (tail : PairLE xs ys) :
     PairLE (x::xs) (y::ys)
theorem quantizedEnvelope (cost matched target : List Nat)
    (hm : PairLE matched target) :
    dot (matched.zip cost) ≤ dot (target.zip cost) := by
  induction hm generalizing cost with
  | nil => simp
  | cons h ht ih =>
    cases cost with
    | nil => simp
    | cons c cs =>
      simp only [List.zip_cons_cons,dot]
      exact Nat.add_le_add (Nat.mul_le_mul_right c h) (ih cs)

/-- Cleared exact square factor at the Sine leading saddle:
rational specialization after clearing scale denominators. -/
theorem saddleIdentity (x r : Int) :
    x*x*x-3*r*r*x+2*r*r*r=(x-r)*(x-r)*(x+2*r) := by grind

end Bgs.OneSpectrumResolutionFinite
#print axioms Bgs.OneSpectrumResolutionFinite.anchoredTube
#print axioms Bgs.OneSpectrumResolutionFinite.movingTube
#print axioms Bgs.OneSpectrumResolutionFinite.positiveRelay
#print axioms Bgs.OneSpectrumResolutionFinite.colorFlow
#print axioms Bgs.OneSpectrumResolutionFinite.crossingDegree
#print axioms Bgs.OneSpectrumResolutionFinite.rectangularPairs
#print axioms Bgs.OneSpectrumResolutionFinite.sameCategoryIdentity
#print axioms Bgs.OneSpectrumResolutionFinite.quantizedEnvelope
#print axioms Bgs.OneSpectrumResolutionFinite.saddleIdentity
