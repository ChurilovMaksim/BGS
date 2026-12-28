import Lean

/-! Constituent exact arithmetic for cubic stationary phase / Cayley windows.
The p-adic logarithm, Gauss sum argument, root count, and asymptotic transfer
are proved analytically and not fully Lean-formalized in this file. -/
namespace Bgs.NativeCubicStationaryPhaseCayleyFinite

theorem discriminantIdentity (a b c x : Int) :
    4*a*(a*x^2+b*x+c)=(2*a*x+b)^2-(b^2-4*a*c) := by grind

theorem derivativeNumerator (P d D Dp D2 : Rat) :
    (d*D-P*Dp)*D2=d*D*D2-P*Dp*D2 := by grind

theorem centerExponent (h M B : Nat) (h1 : M=B+2*h) (h2 : M≤3*h) (h3 : 3*h≤M+2) : B≤h ∧ h≤B+2 := by omega

theorem lowCenterOrder (h B b : Nat) (h1 : b<B) (h2 : B≤h) : 2*b<h+b ∧ h+b<h+B := by omega

theorem quadraticShiftElimination (x y a b : Int) :
    a*(x+y)^2+b*(x+y)-(a*x^2+b*x)=2*a*x*y+a*y^2+b*y := by grind

theorem contentConductor (n r d : Nat) (_h1 : r≤n) (h2 : d≤r) : n-2*r≤n-r-d := by omega

theorem depthInterpolationCleared (n r k : Rat) :
    (2*n-r)*(k-1)+3*r = 2*n*(k-1)-r*(k-4) := by grind

theorem pairRate : (2*(2-1)+3 : Nat)=5 := by decide

theorem thirdRate : (2*(3-1)+3 : Nat)=7 := by decide

theorem fourthRateCleared : (2*(4-1)+3 : Nat)=9 := by decide

theorem highDepthThreshold (n r : Rat) (h : 2*r≥n) : r≥n/2 := by grind

end Bgs.NativeCubicStationaryPhaseCayleyFinite
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.discriminantIdentity
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.derivativeNumerator
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.centerExponent
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.lowCenterOrder
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.quadraticShiftElimination
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.contentConductor
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.depthInterpolationCleared
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.pairRate
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.thirdRate
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.fourthRateCleared
#print axioms Bgs.NativeCubicStationaryPhaseCayleyFinite.highDepthThreshold
