import Lean

/-! Exact finite change of weights, multiplicative two-shore readout and interval error bounds.
The analytic pressure, whole-circle Wiener input and asymptotic local laws are not formalized. -/
namespace Bgs.W6PlanckAngularTiltFinite

structure Atom where
  mass : Rat
  gain : Rat
  detector : Rat
  gate : Rat

def orig : List Atom → Rat
  | [] => 0
  | a :: xs => a.mass * a.detector * a.gate + orig xs

def tilted : List Atom → Rat
  | [] => 0
  | a :: xs => (a.mass * a.gain) * a.detector * (a.gate / a.gain) + tilted xs

/-- All detector and gate signs are permitted; nonzero multiplicative tilts suffice. -/
theorem exactTilt (xs : List Atom) (hn : ∀ a ∈ xs, a.gain ≠ 0) : orig xs = tilted xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    have ha : a.gain ≠ 0 := hn a (by simp)
    have ht : ∀ b ∈ xs, b.gain ≠ 0 := by
      intro b hb
      exact hn b (by simp [hb])
    have hc : a.gain * (a.gate / a.gain) = a.gate := by grind
    simp only [orig, tilted, ih ht]
    grind

structure Phasor where
  re : Rat
  im : Rat

def reSum : List Phasor → Rat
  | [] => 0
  | a::xs => a.re + reSum xs

def imSum : List Phasor → Rat
  | [] => 0
  | a::xs => a.im + imSum xs

def oneShore (z : Phasor) : List Phasor → Rat
  | [] => 0
  | b::ys => z.re*b.re+z.im*b.im+oneShore z ys

def realCross (ys : List Phasor) : List Phasor → Rat
  | [] => 0
  | z::xs => oneShore z ys + realCross ys xs

theorem singleRow (z : Phasor) (ys : List Phasor) :
  oneShore z ys = z.re*reSum ys+z.im*imSum ys := by
  induction ys with
  | nil => simp [oneShore,reSum,imSum]; grind
  | cons y ys ih => simp only [oneShore,reSum,imSum,ih]; grind

/-- Real part of the complete ordered complex cross sum for disjoint labelled shores. -/
theorem twoShoreReadout (xs ys : List Phasor) :
  realCross ys xs = reSum xs * reSum ys + imSum xs * imSum ys := by
  induction xs with
  | nil => simp [realCross,reSum,imSum]; grind
  | cons x xs ih => simp only [realCross,reSum,imSum,ih,singleRow]; grind

/-- Differencing two finite CDF bounds loses at most twice their uniform error. -/
theorem intervalCDF (a b ga gb err : Rat)
  (ha1 : ga-err ≤ a) (ha2 : a ≤ ga+err)
  (hb1 : gb-err ≤ b) (hb2 : b ≤ gb+err) :
  (gb-ga)-2*err ≤ b-a ∧ b-a ≤ (gb-ga)+2*err := by grind

/-- BV threshold error is additive before normalizing the rare Gaussian excess. -/
theorem relativeRare (obs ref eps gain : Rat) (h : 0 ≤ gain)
    (lo : ref-eps ≤ obs) (hi : obs ≤ ref+eps) :
    gain*ref-gain*eps ≤ gain*obs ∧ gain*obs ≤ gain*ref+gain*eps := by
    have h1 := Rat.mul_le_mul_of_nonneg_left lo h
    have h2 := Rat.mul_le_mul_of_nonneg_left hi h
    constructor <;> grind
end Bgs.W6PlanckAngularTiltFinite
