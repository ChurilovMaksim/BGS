import Std

/-! Finite algebraic and combinatorial kernels used in the shadow-track proof.
No formalization of the analytic moving-aperture norm bound or of the final asymptotic
is claimed. No external axioms or admitted statements. -/
namespace Bgs.ShadowTrack

abbrev Point := Int × Int

/-- An integer congruence smaller than one full modulus is an exact equality. -/
theorem shortCongruence (N : Nat) (x y : Int)
    (hs : (x-y).natAbs < N) (hc : (x-y).natAbs % N = 0) : x = y := by
  rw [Nat.mod_eq_of_lt hs] at hc
  have hz : x - y = 0 := Int.natAbs_eq_zero.mp hc
  omega

def cat (p : Point) : Point := (3*p.1 - 4*p.2, -2*p.1 + 3*p.2)

def catPow : Nat → Point → Point
  | 0, p => p
  | n+1, p => cat (catPow n p)

def smallCong (N : Nat) (x y : Point) : Prop :=
  (x.1 - y.1).natAbs < N ∧ (x.2 - y.2).natAbs < N ∧
  (x.1 - y.1).natAbs % N = 0 ∧ (x.2 - y.2).natAbs % N = 0

/-- On a rational grid, a whole small wrapped path has the single ordinary lift. -/
theorem unwrappedShadow (N h : Nat) (p : Nat → Point)
    (one : ∀ j, j < h → smallCong N (p (j+1)) (cat (p j))) :
    ∀ j, j ≤ h → p j = catPow j (p 0) := by
  intro j
  induction j with
  | zero => intro _; rfl
  | succ j ih =>
    intro hj
    obtain ⟨s₁,s₂,c₁,c₂⟩ := one j (by omega)
    have step : p (j+1) = cat (p j) := Prod.ext
      (shortCongruence N _ _ s₁ c₁) (shortCongruence N _ _ s₂ c₂)
    rw [step, ih (by omega)]
    rfl

/-- Entrywise additive phase identity for A=Sᵗ and the physical ordered twist clocks. -/
theorem physicalEntryGauge (x y u v s t : Int) :
    (u - (3*x+2*y))*s + (v - (4*x+3*y))*t =
    (u*s+v*t) - (x*(3*s+4*t) + y*(2*s+3*t)) := by
  grind

/-- Product of these unit-modulus factors only retains the endpoint phase difference. -/
def chainPhase (start : Int) : List Int → Int
  | [] => 0
  | x :: xs => (x-start) + chainPhase x xs

theorem chainTelescope (start : Int) (xs : List Int) :
    start + chainPhase start xs = xs.foldl (fun _ x => x) start := by
  induction xs generalizing start with
  | nil => simp [chainPhase]
  | cons x xs ih =>
    simp only [chainPhase, List.foldl_cons]
    have h := ih x
    omega

/-- Recursive sum over signed nonempty subfamilies; the subtraction consists of the
intersections containing the first successful certificate and at least one other. -/
def signedIE (w : Int) : List Bool → Int
  | [] => 0
  | b :: bs => (if b then w else 0) + signedIE w bs -
                 signedIE (if b then w else 0) bs

theorem signedIE_once (w : Int) (bs : List Bool) :
    signedIE w bs = if bs.any id then w else 0 := by
  induction bs generalizing w with
  | nil => simp [signedIE]
  | cons b bs ih =>
    cases b <;> simp [signedIE, ih]

/-- The selected-minus-old-blank term is a *signed intersection subtraction*, not monotonicity. -/
theorem signedDifference (w : Int) (new old : List Bool) :
    signedIE w new - signedIE (signedIE w new) old =
      if new.any id && !(old.any id) then w else 0 := by
  simp only [signedIE_once]
  cases new.any id <;> cases old.any id <;> simp

theorem periodFiveExample :
    (catPow 5 (1,0)).1 % 41 = 1 ∧ (catPow 5 (1,0)).2 % 41 = 0 := by decide

end Bgs.ShadowTrack

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.ShadowTrack.shortCongruence
#print axioms Bgs.ShadowTrack.unwrappedShadow
#print axioms Bgs.ShadowTrack.physicalEntryGauge
#print axioms Bgs.ShadowTrack.chainTelescope
#print axioms Bgs.ShadowTrack.signedIE_once
#print axioms Bgs.ShadowTrack.signedDifference
#print axioms Bgs.ShadowTrack.periodFiveExample
