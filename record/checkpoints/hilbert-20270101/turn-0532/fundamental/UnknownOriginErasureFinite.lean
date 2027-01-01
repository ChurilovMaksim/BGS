import Lean

/-! Exact finite algebra used by the critical truncated likelihood, continuous mixture, and flag.
It does not formalize Gaussian convergence, Fourier analysis, or Brownian spectral transport. -/
namespace Bgs.UnknownOriginErasureFinite

theorem criticalGaussianSecondExponent (s b : Rat) :
    s*s-b*b/2-(2*s-b)^2/2 = -(s-b)^2 := by grind

theorem hiddenMassFactor (m r h : Rat) :
    m*r+(1-m)*h - m = m*(r-1)+(1-m)*h := by grind

theorem realMatchedMeanScaling (x a : Rat) (h : a*a=2*x) :
    (a*a)/2=x := by grind

theorem nullAndErasedDecisionProb (p alpha : Rat) :
    p + (1-p)*alpha - alpha = p*(1-alpha) := by grind

theorem exactSizeAfterScan (q alpha : Rat) (hq : q ≠ 1) :
    q+(1-q)*(alpha-q)/(1-q)=alpha := by grind

theorem sourcePowerAfterScan (p q alpha : Rat) (hq : q ≠ 1) :
    p+(1-p)*(alpha-q)/(1-q) - (p+(1-p)*alpha)
        = -(1-p)*(1-alpha)*q/(1-q) := by grind

theorem gaussianPhaseRotationNorm (u v x y : Rat) (h : u*u+v*v=1) :
    (u*x-v*y)^2+(u*y+v*x)^2=x*x+y*y := by grind

theorem exactEnergyBracketLow (E d : Rat) :
    (1-d)^2*E=E-2*d*E+d^2*E := by grind

theorem exactEnergyBracketHigh (E d : Rat) :
    (1+d)^2*E=E+2*d*E+d^2*E := by grind

theorem positiveResidualEvent (q r m eps : Rat)
    (h : 1-m-eps ≤ m*r+(1-m)*q) :
    (1-m)*(1-q) ≤ eps+m*r := by grind

#print axioms criticalGaussianSecondExponent
#print axioms hiddenMassFactor
#print axioms realMatchedMeanScaling
#print axioms nullAndErasedDecisionProb
#print axioms exactSizeAfterScan
#print axioms sourcePowerAfterScan
#print axioms gaussianPhaseRotationNorm
#print axioms exactEnergyBracketLow
#print axioms exactEnergyBracketHigh
#print axioms positiveResidualEvent
end Bgs.UnknownOriginErasureFinite
