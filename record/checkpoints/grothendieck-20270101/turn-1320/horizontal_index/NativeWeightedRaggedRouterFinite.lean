import Lean
/-! Scalar arithmetic controls for weighted block-Stinespring inverse.
The analytic spectral core, matrix Kraus identities, physical one-design,
native TRACE2135 and Bott hypotheses are not formalized here. -/
namespace Bgs.NativeWeightedRaggedRouterFinite

theorem scalarKadisonVariance (a b : Rat) : a^2 - 2*a*b + b^2=(a-b)^2 := by grind

theorem twoSourceTriangle (x y : Rat) :
   2*x*x + 2*y*y - (x-y)^2 = (x+y)^2 := by grind

theorem giniDeficit (q : Rat) : 1 - q^2 = (1-q)*(1+q) := by grind

theorem giniDeficitSlack (q : Rat) : 2*(1-q) - (1-q^2) = (1-q)^2 := by grind

theorem badUnionCharge (x y z : Rat) : (x+y+z) - (x+y+2*z) = -z := by grind

theorem dominantGramIdentity (m a b : Rat) :
   2*m^2*(a-b) - m^2*a = m^2*(a-2*b) := by grind

theorem badRatioIdentity (a b : Rat) :
   a^2 - 4*b^2 = (a-2*b)*(a+2*b) := by grind

theorem dominantPhysicalRank (n k : Rat) :
  2*(n-k)-n = n-2*k := by grind

theorem productCrossingMass (n p : Rat) :
   n*p*(1-p)+n*(1-p)*p=2*n*p*(1-p) := by grind

theorem localBottCountExponent : (2 : Nat)*15 < 2*50 := by decide

theorem branchRepairExponent : (2 : Nat)*50 < 75*2 := by decide

#print axioms scalarKadisonVariance
#print axioms twoSourceTriangle
#print axioms giniDeficit
#print axioms giniDeficitSlack
#print axioms badUnionCharge
#print axioms dominantGramIdentity
#print axioms badRatioIdentity
#print axioms dominantPhysicalRank
#print axioms productCrossingMass
#print axioms localBottCountExponent
#print axioms branchRepairExponent
end Bgs.NativeWeightedRaggedRouterFinite
