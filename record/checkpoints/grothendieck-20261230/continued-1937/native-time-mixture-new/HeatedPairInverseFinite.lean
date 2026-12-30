import Lean
/-! Finite algebra for the heated pair-family scalar inverse. Measure convergence,
ODE uniqueness and radial probability identities remain analytic. -/
namespace Bgs.HeatedPairInverseFinite

/-- Continuous stop-loss matching with r=e^{-2a}, denominator cleared. -/
theorem stoplossValueMatching (r v : Rat) (h : r*v=1) :
  -r*(v-r)=-(1-r*r) := by grind

/-- Continuous first derivative across u=1. -/
theorem stoplossDerivativeMatching (r v : Rat) (h : r*v=1) :
  1-r*(v+r)/2=(1-r*r)/2 := by grind

/-- Density pieces plus zero atom have mass one. -/
theorem profileMass (r : Rat) :
  r+(1-r)*(1-r)/2+(1-r*r)/2=1 := by grind

/-- Difference of two Laplace integrals, denominator-cleared. -/
theorem laplaceNormalization (a b : Rat) :
  a*(b+a)-a*(b-a)=2*a*a := by grind

/-- Completing the compact test change-of-variable Jacobian. -/
theorem movingShapeJacobian (d u s : Rat) : d*u*s=s*(d*u) := by grind

#print axioms stoplossValueMatching
#print axioms stoplossDerivativeMatching
#print axioms profileMass
#print axioms laplaceNormalization
#print axioms movingShapeJacobian
end Bgs.HeatedPairInverseFinite
