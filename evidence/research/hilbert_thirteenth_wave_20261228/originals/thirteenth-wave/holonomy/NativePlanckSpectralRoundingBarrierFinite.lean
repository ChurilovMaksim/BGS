import Std
/-! Exact arithmetic core of the single-clock window and forbidden lattice
distance; not a formalization of spectral rounding, gap stability or Sine₂. -/
namespace Bgs.NativePlanckSpectralRoundingBarrierFinite

/-- The selected clock is within one half integer of 3N/2. -/
theorem centerClock (n : Nat) :
    2*(3*n/2) ≤ 3*n ∧ 3*n ≤ 2*(3*n/2)+1 := by omega

/-- For odd N, the doubled clock lies precisely one below 3N. -/
theorem oddClock (n : Nat) (h : n%2=1) :
    2*(3*n/2)+1=3*n := by omega

/-- Integral numerator of the window's distance from its peak at odd N. -/
theorem oddWindowDistance (n : Nat) (h : n%2=1) :
    3*n-2*(3*n/2)=1 := by omega

/-- A nonzero positive lattice difference is too large to lie in the
chosen forbidden pair interval (1/4,5/12), after clearing denominators. -/
theorem positiveDistanceForbidden (n d k : Nat) (hn : 0<n)
    (hd : 2*d≤3*n) (hk : n≤k*n) :
    5*d<12*(k*n) := by omega

/-- The finite-dimensional loss budget for two W factors is additive. -/
theorem twoFactorBudget (a b e : Nat) (ha : a≤e) (hb : b≤e) :
    a+b≤2*e := by omega

/-- Conjugator perturbation budget does not involve the bare power. -/
theorem conjugatorBudget (a b E : Nat) (ha : a≤E) (hb : b≤E) :
    a+b≤2*E := by omega

end Bgs.NativePlanckSpectralRoundingBarrierFinite
#print axioms Bgs.NativePlanckSpectralRoundingBarrierFinite.centerClock
#print axioms Bgs.NativePlanckSpectralRoundingBarrierFinite.oddClock
#print axioms Bgs.NativePlanckSpectralRoundingBarrierFinite.oddWindowDistance
#print axioms Bgs.NativePlanckSpectralRoundingBarrierFinite.positiveDistanceForbidden
#print axioms Bgs.NativePlanckSpectralRoundingBarrierFinite.twoFactorBudget
#print axioms Bgs.NativePlanckSpectralRoundingBarrierFinite.conjugatorBudget
