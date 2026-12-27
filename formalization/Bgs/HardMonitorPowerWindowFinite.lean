import Lean

/-! Exact finite constituents of the shared positive-power code. No assertion
here proves native semiclassical packet bounds or a full Hilbert-space dilation. -/
namespace Bgs.HardMonitorPowerWindowFinite

/-- Finite polarized defect sum along an offset diagonal. -/
def corrSum (q : Nat → Nat → Rat) (s : Nat) : Nat → Rat
  | 0 => 0
  | n+1 => corrSum q s n+q n (n+s)-q (n+1) (n+1+s)

theorem bilinearDefectTelescopes (q : Nat → Nat → Rat) (s n : Nat) :
    corrSum q s n+q n (n+s)=q 0 s := by
  induction n with
  | zero => simp only [corrSum,Nat.zero_add];grind
  | succ n ih => simp only [corrSum];grind

/-- No orbit outside the terminal protected date is needed for a true
power, even for an entry fallen outside the smaller model block. -/
theorem testedDate (j ell s p m : Nat) (hj : j<ell) (hs : s≤p)
    (h : ell-1+p≤m) : j+s≤m := by omega

/-- Before the last displacement, the rank perturbation only acts on
dates strictly smaller than m. -/
theorem noiseDate (j ell s p m : Nat) (hj : j<ell) (hs : s<p)
    (h : ell-1+p≤m) : j+s<m := by omega

def iterateMap {X : Type} (f : X→X) : Nat→X→X
  | 0,x => x
  | n+1,x => f (iterateMap f n x)

/-- If two maps coincide on a genuine orbit up to the penultimate
date, their entire initial power window agrees on the same input. -/
theorem sameOrbitBeforeFeedback {X : Type} (f g : X→X) (x : X) (p : Nat)
    (matchAt : ∀j<p,f (iterateMap g j x)=g (iterateMap g j x)) :
    ∀j≤p, iterateMap f j x=iterateMap g j x := by
  intro j
  induction j with
  | zero => intro _; rfl
  | succ j ih =>
    intro h
    simp only [iterateMap]
    rw [ih (by omega)]
    exact matchAt j (by omega)

/-- Correct signed phase when a forward shift acts on negatively
indexed encoded powers. -/
theorem forwardPhase (j s : Int) : (j+s)+(-j)=s := by omega

/-- Normalized Gram correction stays positive with a doubled defect
bound; scalar core of the inverse square-root normalization. -/
theorem gramLower (mass delta : Rat) (d : delta≤1/2)
    (h : 1-delta≤mass) : 1/2≤mass := by grind

/-- An undamped target cycle can return to the first register exactly
one date after its certified 2-step delay. -/
theorem finiteFeedback :
    (1%3:Nat)≠0 ∧ (2%3:Nat)≠0 ∧ (3%3:Nat)=0 := by decide

#print axioms bilinearDefectTelescopes
#print axioms testedDate
#print axioms noiseDate
#print axioms sameOrbitBeforeFeedback
#print axioms forwardPhase
#print axioms gramLower
#print axioms finiteFeedback
end Bgs.HardMonitorPowerWindowFinite
