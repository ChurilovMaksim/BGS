import Lean

/-! Scalar rational witnesses only. The Hilbert-space interpolation,
fermionic spectral representation and local weak-limit theorem are analytic. -/
namespace Bgs.PauliSaturationFinite

def noHit : List Rat → Rat
  | [] => 1
  | p :: ps => (1-p)*noHit ps

def oneHit : List Rat → Rat
  | [] => 0
  | p :: ps => p*noHit ps+(1-p)*oneHit ps

def hitSum : List Rat → Rat
  | [] => 0
  | p :: ps => p + hitSum ps

theorem stepDefect (p x : Rat) :
  1-(1-p)*x = p+(1-p)*(1-x) := by grind

theorem oneHitStep (p a b : Rat) :
  a+p*(1-a)-(p*a+(1-p)*b) = (1-p)*(a-b)+p*(1-a) := by grind

theorem lossIdentity (p x : Rat) :
  1-(1-p)*x = (1-x)+p*x := by grind

theorem unionStep (p x : Rat) (hp : 0 ≤ p) (hx : x ≤ 1) :
  1-(1-p)*x ≤ (1-x)+p := by
  have h : 0 ≤ p*(1-x) := by exact Rat.mul_nonneg hp (by grind)
  grind

theorem hitBounds (ps : List Rat) (h : ∀ p ∈ ps, 0 ≤ p ∧ p ≤ 1) :
  0 ≤ noHit ps ∧ 0 ≤ oneHit ps ∧ noHit ps + oneHit ps ≤ 1 := by
  induction ps with
  | nil => simp [noHit, oneHit] <;> grind
  | cons p ps ih =>
    have hp := h p (by simp)
    have hs := ih (by intro q hq; exact h q (by simp [hq]))
    simp only [noHit, oneHit]
    have hq : 0 ≤ 1-p := by grind
    have h1 := Rat.mul_nonneg hq hs.1
    have h2 := Rat.mul_nonneg hp.1 hs.1
    have h3 := Rat.mul_nonneg hq hs.2.1
    have h4 := Rat.mul_nonneg hq (show 0 ≤ 1-(noHit ps+oneHit ps) by grind)
    have h5 := Rat.mul_nonneg hp.1 (show 0 ≤ 1-noHit ps by grind)
    grind

theorem lossBound (ps : List Rat) (h : ∀ p ∈ ps, 0 ≤ p ∧ p ≤ 1) :
  1-noHit ps ≤ hitSum ps := by
  induction ps with
  | nil => simp [noHit, hitSum] <;> grind
  | cons p ps ih =>
    have hp := h p (by simp)
    have hs : ∀ q ∈ ps, 0 ≤ q ∧ q ≤ 1 := by intro q hq; exact h q (by simp [hq])
    have hb := hitBounds ps hs
    have hu := unionStep p (noHit ps) hp.1 (by grind)
    have hi := ih hs
    simp only [noHit, hitSum]
    grind

#print axioms stepDefect
#print axioms oneHitStep
#print axioms lossIdentity
#print axioms unionStep
#print axioms hitBounds
#print axioms lossBound
end Bgs.PauliSaturationFinite
