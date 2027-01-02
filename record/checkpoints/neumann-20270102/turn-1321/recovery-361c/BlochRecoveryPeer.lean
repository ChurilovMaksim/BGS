import Std
/-! Independent finite kernels for the signed two-readout calibration and the inverse row test.
These are algebraic constituents, not a formalization of hyperbolic overbooking or the complete asymptotic. -/
namespace Bgs.BlochRecoveryPeer
structure Gauss where
  re : Int
  im : Int
  deriving DecidableEq, Repr
def conj (x : Gauss) : Gauss := ⟨x.re, -x.im⟩
def add (x y : Gauss) : Gauss := ⟨x.re+y.re,x.im+y.im⟩
def prod (x y : Gauss) : Gauss := ⟨x.re*y.re-x.im*y.im,x.im*y.re+x.re*y.im⟩
def total : List Gauss → Gauss
  | [] => ⟨0,0⟩
  | x::xs => add x (total xs)
theorem prodConjExp (s t u v : Gauss) :
    prod (add s u) (conj (add t v)) =
    add (prod s (conj t)) (add (prod u (conj t))
                               (add (prod s (conj v)) (prod u (conj v)))) := by
  cases s; cases t; cases u; cases v; simp [add,prod,conj]; constructor <;> grind
theorem prodSum (s : Gauss) (b : List Gauss) :
    prod s (conj (total b))=total (b.map (fun x => prod s (conj x))) := by
  induction b with
  | nil => cases s; simp [total,prod,conj]
  | cons a r ih =>
    simp only [total,List.map_cons]
    rw [←ih]
    generalize total r = t
    cases t; cases a; cases s; simp [prod,conj,add]; constructor <;> grind
theorem leftProdAdd (s t v : Gauss) :
    prod (add s t) v = add (prod s v) (prod t v) := by
  cases s;cases t;cases v;simp [prod,add];constructor <;> grind
theorem twoShoreExpansion (xs ys : List Gauss) :
    prod (total xs) (conj (total ys)) =
      total (xs.map (fun x => total (ys.map (fun y => prod x (conj y))))) := by
  induction xs with
  | nil => cases yy : total ys; simp [total,prod]
  | cons a r ih =>
    simp only [total,List.map_cons]
    rw [leftProdAdd,ih,prodSum]
def it (L : α→α) (x : α) : Nat → α
  | 0 => x
  | n+1 => L (it L x n)
theorem itAdd (L : α→α) (x : α) (a b : Nat) : it L (it L x a) b = it L x (a+b) := by
  induction b with
  | zero => rfl
  | succ b ih => exact congrArg L ih
theorem periodNoDuplicate (L : α→α) (x : α) (e i j : Nat)
    (hper : it L x e = x) (hmin : ∀ n, 0<n → n<e → it L x n ≠ x)
    (hi : i<j) (hj : j<e) : it L x i ≠ it L x j := by
  intro eq
  have heq := congrArg (fun y => it L y (e-i)) eq
  simp only [itAdd] at heq
  have a : i+(e-i)=e := by omega
  have b : j+(e-i)=e+(j-i) := by omega
  rw [a,b,←itAdd,hper] at heq
  exact hmin (j-i) (by omega) (by omega) heq.symm
#print axioms periodNoDuplicate
theorem adjacentAnd (before now after : Bool) :
    (!before && now && !after) = true ↔ before = false ∧ now = true ∧ after = false := by
  cases before <;> cases now <;> cases after <;> decide
theorem complementSign (pairs sameGeo overlap : Int) :
    ((pairs-sameGeo-overlap)+overlap)+sameGeo=pairs := by omega
theorem oppositeEndpoint (L U y : Int) :
    L≤ -y ∧ -y<U ↔ -U<y ∧ y≤ -L := by omega
theorem primitiveMaskUnion (proper sameGeo bad : Bool) :
    (!(sameGeo || (!proper && !sameGeo && bad))) =
    (!sameGeo && (proper || !bad)) := by
  cases proper <;> cases sameGeo <;> cases bad <;> decide
#print axioms prodConjExp
#print axioms prodSum
#print axioms twoShoreExpansion
#print axioms adjacentAnd
#print axioms complementSign
#print axioms oppositeEndpoint
#print axioms primitiveMaskUnion
end Bgs.BlochRecoveryPeer
