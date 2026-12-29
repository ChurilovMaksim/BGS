/- Finite algebraic guards, not an analytic limit theorem. Dynamics may be arbitrary. -/
import Std
namespace BGS.NativeAllDegreeMovingLinePoissonFinite
/-- Each paired insertion is a genuine cancellation with arbitrary common dynamics/test. -/
def signedReadout {α : Type} (f : α → Int) : List (α × α) → Int
  | [] => 0
  | (x,y)::rest => f x-f y+signedReadout f rest

theorem coincidentPairsLeaveOne {α : Type} (f : α → Int) (xs : List α) (a b : α) :
    signedReadout f ((xs.map (fun x => (x,x))) ++ [(a,b)]) = f a-f b := by
  induction xs with
  | nil => simp [signedReadout]
  | cons x xs ih => simpa [signedReadout] using ih

/-- Hence constancy of a many-pair readout entails constancy on its one-pair
restriction, not merely almost everywhere on that lower-dimensional subset. -/
theorem onePairObstruction {α S : Type} (f : α → Int) (xs : List α) (a b : S → α)
    (u v : S) (h : f (a u)-f (b u) ≠ f (a v)-f (b v)) :
    ¬ ∃ c : Int, ∀ t : S, signedReadout f ((xs.map (fun x => (x,x))) ++ [(a t,b t)]) = c := by
  rintro ⟨c,hc⟩
  have one := hc u
  have two := hc v
  rw [coincidentPairsLeaveOne] at one two
  exact h (one.trans two.symm)

/-- Unchanged marginal constants descend through any finite nonnegative
central-sector mixture; no redrawing a new sector at every date is used. -/
def mixture (p : List (Nat × Nat)) : Nat := match p with
  | [] => 0
  | (w,n)::q => w*n+mixture q

theorem commonSectorValue (weights : List Nat) (k : Nat) :
    mixture (weights.map (fun w => (w,k))) = weights.sum*k := by
  induction weights with
  | nil => simp [mixture]
  | cons w ws ih => simpa [mixture,Nat.add_mul] using congrArg (fun z => w*k+z) ih

end BGS.NativeAllDegreeMovingLinePoissonFinite
