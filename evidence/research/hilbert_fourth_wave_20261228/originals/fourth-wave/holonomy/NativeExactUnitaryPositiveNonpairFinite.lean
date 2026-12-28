import Std

/-! Finite algebraic guards for the exact-unitary functional-calculus witness.
No formalization of Gaussian measures, SCC, quantum calculus or entropy affinity. -/
namespace Bgs.NativeExactUnitaryPositiveNonpairFinite

/-- If the Taylor error is at most half the linear amplitude,
the remaining projected amplitude is at least half the linear amplitude. -/
theorem linearMassSurvives (theta rem lower : Int)
    (_ht : 0 ≤ theta) (hr : 2*rem ≤ theta) (hl : theta-rem ≤ lower) :
    theta ≤ 2*lower := by omega

/-- Exact arithmetic of diagonal entropy decomposition.
After removing a paired component, maximal excess scales by remaining mass. -/
theorem weightedEntropyExcess (base capMass gap totalMass h : Int)
    (_hb : totalMass = base+gap)
    (hbound : h ≤ base+capMass) :
    h-base ≤ capMass := by omega

/-- Two scalar Gaussian Wick pairings give a fixed fourth-moment cap
as soon as both marginal purity contributions are bounded. -/
theorem fourthMomentCap (a b bound : Nat)
    (ha : a ≤ bound) (hb : b ≤ bound) :
    a+b ≤ 2*bound := by omega

/-- Hermitian part and anti-Hermitian part squared masses sum to total.
One must carry at least half. -/
theorem largerPart (a b total : Int)
    (ht : total=a+b) :
    total ≤ 2*a ∨ total ≤ 2*b := by omega

end Bgs.NativeExactUnitaryPositiveNonpairFinite

