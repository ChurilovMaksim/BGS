import Std

/-! Finite/algebraic kernel for the folded support-rank theorem.
This is not a Lean proof of the analytic entropy estimate, torus packet
construction, pressure bounds or infinite-tower cancellation theorem. -/

namespace Bgs.FoldedSupportRankEntropyFinite

/-- Each pair records (number of eligible folded trajectories, independent
columns) at one residue.  The three totals are distinct: ranks are paid only
once per base date, not once per eligible lift. -/
def eligible : List (Nat × Nat) → Nat
  | [] => 0
  | p :: ps => p.1 + eligible ps

def losses : List (Nat × Nat) → Nat
  | [] => 0
  | p :: ps => p.2 + losses ps

def freedoms : List (Nat × Nat) → Nat
  | [] => 0
  | p :: ps => (p.1 - p.2) + freedoms ps

theorem folded_rank_budget (ps : List (Nat × Nat))
    (h : ∀ p ∈ ps, p.2 ≤ p.1) :
    freedoms ps + losses ps = eligible ps := by
  induction ps with
  | nil => rfl
  | cons p tail ih =>
    have hp : p.2 ≤ p.1 := h p (by simp)
    have ht : ∀ z ∈ tail, z.2 ≤ z.1 := by
      intro z hz
      exact h z (by simp [hz])
    have htail := ih ht
    simp only [freedoms, losses, eligible]
    omega

/-- Normalizing at an anchor injects an entire controlled affine fiber into
the homogeneous allowed set.  The needed closure is only for differences of
the controlled packet domain, not the generally nonclosed full calendar. -/
theorem translated_fiber_injection {X Y : Type}
    (F : X → Y) (subX : X → X → X) (a : X) (zero : Y)
    (small allowed : X → Prop)
    (hsmall : ∀ x, small x → allowed (subX x a))
    (hzero : ∀ x, F x = F a → F (subX x a) = zero)
    (hcancel : ∀ x y, subX x a = subX y a → x = y) :
    ∃ f : {x : X // small x ∧ F x = F a} →
      {v : X // allowed v ∧ F v = zero}, ∀ x y, f x = f y → x = y := by
  let f : {x : X // small x ∧ F x = F a} →
      {v : X // allowed v ∧ F v = zero} := fun x =>
    ⟨subX x.val a, hsmall x.val x.property.1, hzero x.val x.property.2⟩
  refine ⟨f, ?_⟩
  intro x y heq
  have hc : subX x.val a = subX y.val a := congrArg Subtype.val heq
  exact Subtype.ext (hcancel x.val y.val hc)

/-- Exact native numerators; both specified denominators below are even.
No floating point or unverified phase is used. -/
abbrev Pt := Int × Int

def lin (z : Pt) : Pt := (3*z.1-4*z.2, -2*z.1+3*z.2)
def reduceD (d : Int) (z : Pt) : Pt := (z.1 % d, z.2 % d)
def tstep (d : Int) (z : Pt) : Pt := reduceD d (lin z)
def stepN (d : Int) : Nat → Pt → Pt
  | 0, z => z
  | n+1, z => tstep d (stepN d n z)

def minusP (w z : Pt) : Pt := (w.1-z.1, w.2-z.2)
def cnum (d z : Int) : Int := (z+d/2)%d-d/2
def center (d : Int) (z : Pt) : Pt := (cnum d z.1, cnum d z.2)
def digitNumer (d : Int) (n : Nat) (z : Pt) : Pt :=
  let w := stepN d n z
  minusP (center d (tstep d w)) (lin (center d w))
def orbit4 (d : Int) (z : Pt) : List Pt :=
  [stepN d 0 z, stepN d 1 z, stepN d 2 z, stepN d 3 z]
def prim4 (d : Int) (z : Pt) : Prop :=
  stepN d 4 z = z ∧ stepN d 1 z ≠ z ∧ stepN d 2 z ≠ z ∧ stepN d 3 z ≠ z

def x4 : Pt := (624,456)
def y4 : Pt := (576,408)
def a4 : Pt := reduceD 1152 (minusP y4 x4)
def b4 : Pt := reduceD 1152 (minusP (stepN 1152 2 y4) x4)

/-- Actual ordered least-period-four pair on the native structural torus.
It has at least two genuinely distinct eligible displacement-orbit labels
for the repeated two-edge calendar {0,2}, not merely two roots of one label. -/
theorem native_two_distinct_labels :
    prim4 1152 x4 ∧ prim4 1152 y4 ∧ y4 ∉ orbit4 1152 x4 ∧
    b4 ∉ orbit4 1152 a4 ∧ a4 ≠ (0,0) ∧ b4 ≠ (0,0) ∧
    digitNumer 1152 1 a4 = (0,0) ∧ digitNumer 1152 3 a4 = (0,0) ∧
    digitNumer 1152 1 b4 = (0,0) ∧ digitNumer 1152 3 b4 = (0,0) := by
  unfold prim4
  decide

/-- At the negative half seam a period-two displacement has zero digit off
{0}, but its negative does not.  The unrestricted S_E is not a subgroup. -/
theorem native_nonclosure_at_seam :
    stepN 32 2 (16,12) = (16,12) ∧ digitNumer 32 1 (16,12) = (0,0) ∧
    digitNumer 32 1 (reduceD 32 (minusP (0,0) (16,12))) ≠ (0,0) := by
  decide

end Bgs.FoldedSupportRankEntropyFinite

#print axioms Bgs.FoldedSupportRankEntropyFinite.folded_rank_budget
#print axioms Bgs.FoldedSupportRankEntropyFinite.translated_fiber_injection
#print axioms Bgs.FoldedSupportRankEntropyFinite.native_two_distinct_labels
#print axioms Bgs.FoldedSupportRankEntropyFinite.native_nonclosure_at_seam
