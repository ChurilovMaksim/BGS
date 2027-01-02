import Lean
/-! Exact finite arithmetic of the visible triangular coordinate system. -/
namespace Bgs.HigherRankSpectralLawFinite
theorem calibratedShift (a b c : Int) (h1 : b≤c) (h2 : c≤a) :
    0≤a-c ∧ b-c≤0 := by omega
theorem noPositiveBeyondGuard (x b c : Int) (hx : x≤b) (h : b≤c) : x-c≤0 := by omega
theorem noNegativeBeforeGuard (x a c : Int) (hx : a≤x) (h : c≤a) : 0≤x-c := by omega
theorem boundedDominance (a b c d : Int) (h1 : a≤b) (h2 : b≤c) (h3 : c≤d) :
    a≤c ∧ b≤d := by omega
theorem cartanTracePositive (x y : Rat) (hx : 0<x) (hy : 0≤y) : 0<x+y := by grind
theorem positiveCoefficientInvert (a x y z : Rat) (_ha : a≠0) (h : a*x+y=z) :
    a*x=z-y := by grind
theorem triangularUniqueness (a x y b : Rat) (ha : a≠0) (h1 : a*x=b) (h2 : a*y=b) :
    x=y := by grind
theorem tensorSlotLength (m p q : Nat) (hp : p≤m) (hq : q≤m) :
    p+q≤2*m := by omega
#print axioms calibratedShift
#print axioms noPositiveBeyondGuard
#print axioms noNegativeBeforeGuard
#print axioms boundedDominance
#print axioms cartanTracePositive
#print axioms positiveCoefficientInvert
#print axioms triangularUniqueness
#print axioms tensorSlotLength
end Bgs.HigherRankSpectralLawFinite
