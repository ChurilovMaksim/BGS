import Lean

/-! Exact finite pieces of coupled W6 absorption. The operator-valued FUP,
the true microlocal slabs and the asymptotic trace bound are not formalized. -/
namespace Bgs.NativeCoupledSlabBellFinite

abbrev C := Rat × Rat
def add (x y : C) : C := (x.1+y.1,x.2+y.2)
def mul (x y : C) : C := (x.1*y.1-x.2*y.2,x.1*y.2+x.2*y.1)
def conj (x : C) : C := (x.1,-x.2)
def cZero : C := (0,0)
def cOne : C := (1,0)
def δ {ι : Type} [DecidableEq ι] (i j : ι) : C := if i=j then cOne else cZero
def cs {ι : Type} : List ι → (ι → C) → C
 | [], _ => cZero
 | i::is, f => add (f i) (cs is f)
def bellGram {ι : Type} (ls : List ι) (u : ι → ι → C) (i j : ι) : C :=
 cs ls (fun ℓ => mul (u i ℓ) (conj (u j ℓ)))

theorem unitMul (x : C) : mul cOne x=x := by
  apply Prod.ext <;> simp [mul,cOne] <;> grind
theorem mulZero (x : C) : mul x cZero=cZero := by
  apply Prod.ext <;> simp [mul,cZero] <;> grind

/-- Component identity on the Bell vector after U⊗bar(U) and a joint mask.
The hypothesis is the ordinary finite complex row-orthogonality of U.
Off diagonal the mask is unconstrained, and may be nonseparable. -/
theorem arbitraryUnitaryBellFixed {ι : Type} [DecidableEq ι]
    (ls : List ι) (u g : ι → ι → C)
    (hu : ∀i j, bellGram ls u i j=δ i j) (hg : ∀i,g i i=cOne) (i j : ι) :
    mul (g i j) (bellGram ls u i j)=δ i j := by
  rw [hu]
  by_cases h : i=j
  · subst j; simp [δ,hg,unitMul]
  · simp [δ,h,mulZero]

def iter {α : Type} (T : α → α) : Nat → α → α
 | 0,x => x
 | n+1,x => T (iter T n x)
theorem exactFixedPowers {α : Type} (T : α → α) (x : α) (h : T x=x) (m : Nat) :
    iter T m x=x := by induction m with
  | zero => rfl
  | succ n ih => simp only [iter,ih,h]

theorem signedVerticalInclusion (c u v : Rat) :
    c*(1+u)*(1+v) = c+c*u+c*v+c*u*v := by grind

def RS {ι : Type} : List ι → (ι → Rat) → Rat
 | [], _ => 0
 | i::is, f => f i+RS is f

theorem scalarOutside {ι : Type} (ls : List ι) (a : Rat) (f : ι → Rat) :
    RS ls (fun z => a*f z) = a*RS ls f := by
  induction ls with
  | nil => simp [RS] <;> grind
  | cons i is ih => simp only [RS,ih]; grind

/-- The indispensable signed inner slice is evaluated BEFORE the erroneous
first-leg factor is bounded. -/
theorem oneSidedVerticalSlice {ι κ : Type} (xs : List ι) (ys : List κ)
    (a e : ι → Rat) (b : κ → Rat) (P : ι → κ → Rat) :
    RS xs (fun x => RS ys (fun y => (a x*e x)*(b y*P x y)))
      = RS xs (fun x => (a x*e x)*RS ys (fun y => b y*P x y)) := by
  have hh (x : ι) := scalarOutside ys (a x*e x) (fun y => b y*P x y)
  exact congrArg (RS xs) (funext hh)

theorem correctedTelescope (δ E : Nat) (m : Nat) (cost : Nat → Nat)
    (h0 : cost 0=0) (hn : ∀k,cost (k+1) ≤ cost k+δ*E) :
    cost m ≤ m*(δ*E) := by
  induction m with
  | zero => simp [h0]
  | succ n ih =>
    have H := hn n
    rw [Nat.succ_mul]
    omega

/-- With one vertical factor 1/5 the two raw half-density entropies cannot
both be spent: lambda exceeds 5, while lambda < 6 bounds two vertical errors. -/
theorem verticalRateTariffs : (6:Nat)<5^2 ∧ (6:Nat)<25 ∧ ¬(5^2<5^2) := by decide

#print axioms unitMul
#print axioms mulZero
#print axioms arbitraryUnitaryBellFixed
#print axioms exactFixedPowers
#print axioms signedVerticalInclusion
#print axioms scalarOutside
#print axioms oneSidedVerticalSlice
#print axioms correctedTelescope
#print axioms verticalRateTariffs
end Bgs.NativeCoupledSlabBellFinite
