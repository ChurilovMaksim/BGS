import Std
/-! Unbounded-size exact rational finite-law form of the optical rigidity in 0c71d37b.
    This file does not use the analytic CLT or claim to formalize its measure-theoretic limit. -/
namespace OpticalRigidityFiniteLaw
def amp (x u : Rat) : Rat := (1-2*x+u)*(1-u)
def loss (s : Rat) : Rat := (s-1)^2/((1+s)*(1+2*s))
def measured (s : Rat) : Rat := 1/2-4/(1+s)+(9/2)/(1+2*s)
theorem quarticClosure (x u : Rat) : 1-amp x u=2*(1-u)*x+u*u := by
  unfold amp
  grind
theorem laplaceCleared (s : Rat) :
  2*(s-1)^2 = (1+s)*(1+2*s)-8*(1+2*s)+9*(1+s) := by grind
theorem sqNonnegative (x : Rat) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Rat.mul_nonneg hx hx
  · have nn : 0 ≤ -x := by grind
    have hh := Rat.mul_nonneg nn nn
    grind
theorem divNonnegative (a b : Rat) (ha : 0≤a) (hb : 0<b) : 0≤a/b := by
  by_cases hc : a/b<0
  · have hh := @Rat.div_mul_cancel a b (by grind)
    have hpos := @Rat.mul_pos (-(a/b)) b (by grind) hb
    grind
  · grind
theorem ampNonnegative (x u : Rat) (hcu : x*x ≤ u) (hu : u≤1) : 0≤amp x u := by
  have hh := sqNonnegative (1-x)
  have hn : 0≤1-2*x+u := by grind
  exact Rat.mul_nonneg hn (by grind)
theorem lossNonnegative (s : Rat) (hs : 0≤s) : 0≤loss s := by
  have hn := sqNonnegative (s-1)
  have ha : 0<1+s := by grind
  have hb : 0<1+2*s := by grind
  exact divNonnegative _ _ (by grind) (Rat.mul_pos ha hb)
theorem lossZeroIff (s : Rat) (hs : 0≤s) : loss s=0 ↔ s=1 := by
  unfold loss
  have ha : 0<1+s := by grind
  have hb : 0<1+2*s := by grind
  have hp := Rat.mul_pos ha hb
  have hn : (1+s)*(1+2*s) ≠ 0 := by grind
  have he := @Rat.div_mul_cancel ((s-1)^2) _ hn
  constructor
  · intro h0
    rw [h0] at he
    grind
  · intro h1
    subst s
    decide +kernel
theorem measuredEqualsLoss (s : Rat) (hs : 0≤s) : measured s=loss s := by
  unfold measured loss
  have ha : 0<1+s := by grind
  have hb : 0<1+2*s := by grind
  have hp := Rat.mul_pos ha hb
  have e1 := @Rat.div_mul_cancel 4 (1+s) (by grind)
  have e2 := @Rat.div_mul_cancel (9/2) (1+2*s) (by grind)
  have e3 := @Rat.div_mul_cancel ((s-1)^2) ((1+s)*(1+2*s)) (by grind)
  have hh := laplaceCleared s
  grind
theorem zeroMeanAmplitudeNonpositiveRealPart (x u : Rat) (hz : 0≤u) (ho : u≤1)
    (ha : amp x u=1) : x≤0 := by
  have h := quarticClosure x u
  by_cases hx : 0<x
  · have hy : 0<1-u := by unfold amp at ha; grind
    have hP := Rat.mul_pos hx hy
    have hS := Rat.mul_nonneg hz hz
    grind
  · grind
theorem zeroRealForcesZeroRadius (x u : Rat) (ha : amp x u=1) (hx : x=0) : u=0 := by
  have hh := quarticClosure x u
  grind
structure Atom where
  mass : Rat
  realPart : Rat
  normSquared : Rat
  massPos : 0<mass
  diskLower : realPart*realPart≤normSquared
  diskUpper : normSquared≤1

def sumBy {α : Type} (ls : List α) (f : α → Rat) : Rat :=
  (ls.map f).sum
theorem sumNonnegative {α : Type} (ls : List α) (f : α → Rat)
    (h : ∀ a ∈ ls, 0≤ f a) : 0 ≤ sumBy ls f := by
  induction ls with
  | nil => simp [sumBy]
  | cons a t ih =>
    have h1 : 0≤f a := h a (by simp)
    have h2 := ih (fun v hv => h v (by simp [hv]))
    simp [sumBy] at h2 ⊢
    grind
theorem zeroSumNonnegative {α : Type} (ls : List α) (f : α → Rat)
    (h : ∀ a ∈ ls, 0≤ f a) (hz : sumBy ls f=0) :
    ∀ a ∈ ls, f a=0 := by
  induction ls with
  | nil => simp
  | cons a t ih =>
    have h1 : 0≤f a := h a (by simp)
    have ht : ∀ v ∈ t, 0≤f v := fun v hv => h v (by simp [hv])
    have h2 := sumNonnegative t f ht
    have hc : f a + sumBy t f = 0 := by simpa [sumBy] using hz
    have hA : f a=0 := by grind
    have hT : sumBy t f=0 := by grind
    have hi := ih ht hT
    intro v hv
    rcases List.mem_cons.mp hv with hev | hov
    · subst v; exact hA
    · exact hi v hov
theorem weightedMeasuredNonnegative (a : Atom) :
    0≤a.mass * measured (amp a.realPart a.normSquared) := by
  have h := ampNonnegative _ _ a.diskLower a.diskUpper
  rw [measuredEqualsLoss _ h]
  exact Rat.mul_nonneg (by have := a.massPos; grind) (lossNonnegative _ h)
theorem sumNeg {α : Type} (ls : List α) (f : α → Rat) :
    sumBy ls (fun x => -(f x)) = -(sumBy ls f) := by
  induction ls with
  | nil => simp [sumBy]
  | cons a t ih =>
    simp [sumBy] at ih ⊢
    grind
/-- Arbitrary positive rational finite measure in the disk, no bound on its support size
or its atom weights. The exact optical test and zero analytic first moment force every
atom to be the disk center. No false single-point inference is used. -/
theorem finiteOpticalIdentifiability (ls : List Atom)
    (realAnchor : sumBy ls (fun a => a.mass*a.realPart)=0)
    (readout : sumBy ls (fun a => a.mass*measured (amp a.realPart a.normSquared))=0) :
    ∀ a ∈ ls, a.realPart=0 ∧ a.normSquared=0 := by
  have hM := zeroSumNonnegative ls _ (fun a _ => weightedMeasuredNonnegative a) readout
  have hA : ∀ a ∈ ls, amp a.realPart a.normSquared=1 := by
    intro a ha
    have hm := hM a ha
    have h := ampNonnegative _ _ a.diskLower a.diskUpper
    rw [measuredEqualsLoss _ h] at hm
    have hp := a.massPos
    exact (lossZeroIff _ h).mp (by grind)
  have hX : ∀ a ∈ ls, a.realPart≤0 := by
    intro a ha
    have h := sqNonnegative a.realPart
    have hu := a.diskLower
    exact zeroMeanAmplitudeNonpositiveRealPart _ _ (by grind) a.diskUpper (hA a ha)
  have hNeg := sumNeg ls (fun a => a.mass*a.realPart)
  have hz : sumBy ls (fun a => -(a.mass*a.realPart))=0 := by grind
  have hNon : ∀ a ∈ ls, 0≤ -(a.mass*a.realPart) := by
    intro a ha
    have h := hX a ha
    have hp := a.massPos
    have pr := @Rat.mul_nonneg a.mass (-a.realPart) (by grind) (by grind)
    grind
  have hAll := zeroSumNonnegative ls _ hNon hz
  intro a ha
  have hy := hAll a ha
  have hp := a.massPos
  have hx : a.realPart=0 := by grind
  exact ⟨hx,zeroRealForcesZeroRadius _ _ (hA a ha) hx⟩
/-- The angular mean anchor is necessary, already for this exact rational datum. -/
def noAnchor : Atom := ⟨1, -1/4, 1/2, by decide +kernel,
  by decide +kernel, by decide +kernel⟩
theorem missingAnchorActuallyFails :
    measured (amp noAnchor.realPart noAnchor.normSquared)=0 ∧ noAnchor.normSquared≠0 ∧
    noAnchor.realPart≠0 := by decide +kernel
#print axioms missingAnchorActuallyFails
#print axioms quarticClosure
#print axioms laplaceCleared
#print axioms sqNonnegative
#print axioms divNonnegative
#print axioms ampNonnegative
#print axioms lossNonnegative
#print axioms lossZeroIff
#print axioms measuredEqualsLoss
#print axioms zeroMeanAmplitudeNonpositiveRealPart
#print axioms zeroRealForcesZeroRadius
#print axioms sumNonnegative
#print axioms zeroSumNonnegative
#print axioms weightedMeasuredNonnegative
#print axioms sumNeg
#print axioms finiteOpticalIdentifiability
end OpticalRigidityFiniteLaw
