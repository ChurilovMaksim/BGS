import Lean

/-! Exact finite ingredients of the critical induced-symbol norm proof:
a nonsplit model cocycle, arbitrary change of section, transport ordering,
and the finite-section positive witness. No semiclassical asymptotics. -/
namespace Bgs.NativeCriticalJetInducedFinite

structure Heis where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq

def mul (g h : Heis) : Heis :=
  ⟨g.x+h.x,g.y+h.y,g.z+h.z+g.x*h.y⟩
def act (g : Heis) (a : Int × Int) : Int × Int :=
  (g.x+a.1,g.y+a.2)
def weight (g : Heis) (a : Int × Int) : Int := g.z+g.x*a.2

/-- Computes the nontrivial vertical character exponent along a product
of lifted quotient shifts in the Heisenberg extension. -/
theorem heisCocycle (g h : Heis) (a : Int × Int) :
    weight (mul g h) a = weight g (act h a) + weight h a := by
  cases g; cases h; cases a
  simp only [weight,mul,act]
  grind

/-- The extra terms introduced by an arbitrary section cancel on every
composition; no assumption on the chosen section increments is needed. -/
theorem sectionGauge {Q : Type} (s : Q → Int) (a b c : Q) (w₁ w₂ : Int) :
    (w₁ + s b - s c) + (w₂ + s a - s b) = (w₁+w₂) + s a - s c := by
  omega

/-- Negative cat charge on the target row implements the positive
conjugation action in the symbol covariance law. -/
theorem markedTransport (rA rB rG : Int) (h : rB = rG + rA) :
    (-rB) + rG = -rA := by omega

/-- A false untwisted model loses the unit central commutator even
though the quotient horizontal translations commute. -/
theorem nonsplitOrder :
    (mul ⟨1,0,0⟩ ⟨0,1,0⟩).z - (mul ⟨0,1,0⟩ ⟨1,0,0⟩).z = 1 := by decide

/-- The sum of nonnegative diagonal contributions on a finite section
dominates any selected coordinate of that section. -/
theorem finiteSectionDominates (xs : List Rat) (v : Rat)
    (hx : ∀ a ∈ xs, 0 ≤ a) (hv : v ∈ xs) : v ≤ xs.sum := by
  induction xs with
  | nil => simp at hv
  | cons a t ih =>
    have ha := hx a (by simp)
    have ht : ∀ z ∈ t, 0 ≤ z := by
      intro z hz
      exact hx z (by simp [hz])
    have hn : 0 ≤ t.sum := by
      clear ih hv hx
      induction t with
      | nil => simp
      | cons b s ihs =>
        have hb := ht b (by simp)
        have hs : ∀ z ∈ s, 0 ≤ z := by
          intro z hz
          exact ht z (by simp [hz])
        have hi := ihs hs
        simp only [List.sum_cons]
        grind
    simp only [List.mem_cons] at hv
    simp only [List.sum_cons]
    rcases hv with he | he
    · grind
    · have h := ih ht he
      grind

end Bgs.NativeCriticalJetInducedFinite
