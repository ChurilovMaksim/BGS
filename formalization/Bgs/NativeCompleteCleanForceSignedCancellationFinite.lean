import Lean

/-! Finite algebraic kernels only: cyclic gauge recurrence, fibre
uniqueness in integral lifts, and the square-mass estimate for a
nonnegative absolute-mass array. No analytic Ward/quantum limit proved. -/
namespace Bgs.NativeCompleteCleanForceSignedCancellationFinite

def force (a b c : Int) : Int := 6*b-a-c

def gaugeX (b c : Int) : Int := c-6*b

def gaugeMark (a b c : Int) : Int := c-6*b+a

theorem markIsNegativeForce (a b c : Int) : gaugeMark a b c = -force a b c := by
  simp [gaugeMark, force]
  omega

theorem gaugeRecurrenceX (a b c : Int) :
    gaugeX b c = -a + gaugeMark a b c := by
  simp [gaugeX, gaugeMark]
  omega

theorem gaugeRecurrenceY (a b : Int) : gaugeX a b + 6*a = b := by
  simp [gaugeX]

/-- A force and two initial lifts determine the next lift. -/
theorem forceDeterminesNext (a b c d : Int) (h : force a b c = force a b d) : c=d := by
  simp [force] at h
  omega

def mass : List Rat → Rat
  | [] => 0
  | a::s => a+mass s

def squareMass : List Rat → Rat
  | [] => 0
  | a::s => a*a+squareMass s

/-- For nonnegative absolute masses, the squared l1 bound pays all bins
without an extra cardinality factor. -/
theorem massNonnegative (s : List Rat) (h : ∀ a ∈ s, 0≤a) : 0≤mass s := by
  induction s with
  | nil => simp [mass]
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ t, 0≤b := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    simp [mass]
    grind

theorem squareMassBound (s : List Rat) (h : ∀ a ∈ s, 0≤a) :
    squareMass s ≤ (mass s)*(mass s) := by
  induction s with
  | nil => simp [squareMass,mass] <;> grind
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ t, 0≤b := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    have hp := Rat.mul_nonneg ha (massNonnegative t ht)
    simp [squareMass,mass]
    grind

end Bgs.NativeCompleteCleanForceSignedCancellationFinite
