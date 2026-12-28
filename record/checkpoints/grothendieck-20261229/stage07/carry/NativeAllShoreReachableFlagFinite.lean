import Lean

/-! Exact finite pieces of arbitrary fixed-arity W6: a reachable, unobservable
upper flag, arbitrary chronological flags preserving their central quotient;
weighted triangular scaling; the tensor perturbation bound; extracting active
date factors before signed slicing. No infinite-dimensional FUP / W6 limit
is asserted formal here. -/
namespace Bgs.NativeAllShoreReachableFlagFinite

structure State (R G W : Type) where
  r : R
  p : G
  w : W

structure FlagStep (R G W : Type) (z : W) where
  reach : R → G → W → R
  centre : G → W → G
  inner : W → W
  guiding : G → G
  noHidden : inner z=z
  quotient : ∀p, centre p z=guiding p

def step {R G W : Type} {z : W} (f : FlagStep R G W z) (v : State R G W) : State R G W :=
  ⟨f.reach v.r v.p v.w,f.centre v.p v.w,f.inner v.w⟩

def chron {R G W : Type} {z : W} : List (FlagStep R G W z) → State R G W → State R G W
  | [],v => v
  | a::as,v => chron as (step a v)

def guide {R G W : Type} {z : W} : List (FlagStep R G W z) → G → G
  | [],x => x
  | a::as,x => guide as (a.guiding x)

/-- Every chronological chain of arbitrary upper flags gives its genuine
central quotient when the unobservable-last slot starts zero. The first
(reached) slot can be completely arbitrary and history-dependent. -/
theorem reachableUnobservable {R G W : Type} {z : W}
    (xs : List (FlagStep R G W z)) (v : State R G W) (hv : v.w=z) :
    (chron xs v).p=guide xs v.p ∧ (chron xs v).w=z := by
  induction xs generalizing v with
  | nil => exact ⟨rfl,hv⟩
  | cons a as ih =>
    have hn : (step a v).w=z := by simp [step,hv,a.noHidden]
    have hp : (step a v).p=a.guiding v.p := by simp [step,hv,a.quotient]
    obtain ⟨hx,hw⟩ := ih (step a v) hn
    simp only [chron,guide]
    exact ⟨by rw [←hp,hx],hw⟩

abbrev Triple := Int × Int × Int
def scl (t : Int) (x : Triple) : Triple := (x.1,t*x.2.1,t^2*x.2.2)
def tri (a b c d e f : Int) (x : Triple) : Triple :=
  (a*x.1+b*x.2.1+c*x.2.2,d*x.2.1+e*x.2.2,f*x.2.2)
def mag (s : Int) (x : Triple) : Triple := (s*x.1,s*x.2.1,s*x.2.2)

/-- Cleared diagonal similarity. For S=(1,t,t²), the two short off-diagonals
lose one power of t and the long off-diagonal two powers. -/
theorem reachableFlagRescaling (t a b c d e f : Int) (x : Triple) :
    mag (t^2) (scl t (tri a b c d e f x)) =
     tri (t^2*a) (t*b) c (t^2*d) (t*e) (t^2*f) (scl t x) := by
  apply Prod.ext
  · simp [mag,scl,tri]; grind
  · apply Prod.ext <;> simp [mag,scl,tri] <;> grind

def pn (x : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => x*pn x n

theorem pnNonnegative (x : Rat) (h : 0 ≤ x) (n : Nat) : 0 ≤ pn x n := by
  induction n with
  | zero => simp [pn] <;> decide
  | succ n ih => exact Rat.mul_nonneg h ih

/-- Rational Bernoulli upper majorant: (1+x)^n*(1-n*x)≤1 for x≥0.
At x=1/(100n) this gives the uniform bound 100/99, independent of n. -/
theorem tensorTariff (x : Rat) (hx : 0 ≤ x) (n : Nat) :
    pn (1+x) n * (1-(n:Rat)*x) ≤ 1 := by
  induction n with
  | zero => simp [pn] <;> grind
  | succ n ih =>
    have hp := pnNonnegative (1+x) (by grind) n
    have hc : (0:Rat) ≤ n := Rat.natCast_nonneg
    have hnx : 0 ≤ ((n:Rat)+1)*x := Rat.mul_nonneg (by grind) hx
    have hnn := Rat.mul_nonneg hnx hx
    have h₁ : (1+x)*(1-((n:Rat)+1)*x) ≤ 1-(n:Rat)*x := by grind
    have h₂ := Rat.mul_le_mul_of_nonneg_right h₁ hp
    simp only [pn]
    have hs : ((n+1:Nat):Rat)=(n:Rat)+1 := by simp [Rat.natCast_add]
    rw [hs]
    grind

theorem numericInnerGap : (100:Nat)*1000 < 1011*99 ∧ (35:Nat)+1 < 40 := by decide

def hitProd (a : Rat) : List (Bool × Rat) → Rat
  | [] => 1
  | (hit,g)::xs => (if hit then a*g else g)*hitProd a xs
def baseProd : List (Bool × Rat) → Rat
  | [] => 1
  | (_,g)::xs => g*baseProd xs
def hitCount : List (Bool × Rat) → Nat
  | [] => 0
  | (hit,_)::xs => if hit then hitCount xs+1 else hitCount xs

/-- Exact outside scalar from designated real hits before any summation of
the remaining nonseparable function. -/
theorem pullDistinguishedHits (a : Rat) (xs : List (Bool × Rat)) :
    hitProd a xs=pn a (hitCount xs)*baseProd xs := by
  induction xs with
  | nil => simp [hitProd,pn,hitCount,baseProd] <;> grind
  | cons g gs ih =>
    rcases g with ⟨b,v⟩; cases b <;>
      simp only [hitProd,hitCount,baseProd,Bool.false_eq_true,↓reduceIte,pn,ih] <;> grind

theorem fixedRootBudget (radChoices lagChoices roots a b : Nat)
    (rad : radChoices≤a) (lag : lagChoices≤b) :
    roots*(radChoices*lagChoices) ≤ roots*(a*b) :=
  Nat.mul_le_mul_left roots (Nat.mul_le_mul rad lag)

#print axioms reachableUnobservable
#print axioms reachableFlagRescaling
#print axioms pnNonnegative
#print axioms tensorTariff
#print axioms numericInnerGap
#print axioms pullDistinguishedHits
#print axioms fixedRootBudget
end Bgs.NativeAllShoreReachableFlagFinite
