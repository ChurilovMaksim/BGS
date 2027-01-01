import Lean
/-! Bounded rational identities for determinant factor Taylor and symmetric
phase algebra. No formalization of Haar law, analytic weak convergence,
Levy graph norm, native BGS, or complex integration. -/
namespace Bgs.RegularSignedSymmetricSmallPhaseFinite

theorem determinantCoefficient (z : Rat) (h : 1-z ≠ 0) :
    -z/(1-z)=1-1/(1-z) := by grind

theorem reciprocalTaylor (x : Rat) (h : 1+x ≠ 0) :
    1/(1+x)=1-x+x*x/(1+x) := by grind

theorem ratioTaylor (d a b : Rat) (h : 1+d*b ≠ 0) :
    (1+d*a)/(1+d*b) = 1+d*(a-b)-d*d*b*(a-b)/(1+d*b) := by grind

theorem symmetricPhaseLinear (c s : Rat) :
    (c-1)+(c-1)= -2*(1-c) ∧ s+(-s)=0 := by grind

theorem gammaMeanRatioStep (N j : Rat) (h : N-j ≠ 0) :
    N/(N-j)-1=j/(N-j) := by grind

#print axioms determinantCoefficient
#print axioms reciprocalTaylor
#print axioms ratioTaylor
#print axioms symmetricPhaseLinear
#print axioms gammaMeanRatioStep
end Bgs.RegularSignedSymmetricSmallPhaseFinite
