import Lean
/-! Finite algebra for the moving subordination analytic multiplier extension.
Univalence, Lagrange contour change, Hardy/Dirichlet and native resolvent bounds
are analytic and not claimed formalized. -/
namespace Bgs.PrimitiveSubordinationMultiplierFinite

/-- psi=w*phi derivative identity, denominator-cleared. -/
theorem logarithmicDerivative (w phi dphi : Rat) :
  w*(phi+w*dphi)=w*phi+w*w*dphi := by grind

/-- Fixed-band weighted Dirichlet term bound. -/
theorem degreeWeight (p B N v : Rat) (hp : 0≤p) (hv : 0≤v) (hb : p≤B*N) :
  p*p*v≤B*N*p*v := by
  have h1 : 0≤B*N-p := by grind
  have h2 := Rat.mul_nonneg h1 hp
  have h3 := Rat.mul_nonneg h2 hv
  grind

/-- Difference of squared coefficient masses factorizes. -/
theorem coefficientSquareDiff (x y : Rat) : x*x-y*y=(x-y)*(x+y) := by grind

/-- Analytic determinant ratio multiplication splits perturbation errors. -/
theorem factorMultiply (a b : Rat) : (1+a)*(1+b)-1=a+b+a*b := by grind

/-- Removing early Laurent log coefficients leaves the centered difference. -/
theorem bracketDifference (x y p : Rat) : p*x-p*y=p*(x-y) := by grind

#print axioms logarithmicDerivative
#print axioms degreeWeight
#print axioms coefficientSquareDiff
#print axioms factorMultiply
#print axioms bracketDifference
end Bgs.PrimitiveSubordinationMultiplierFinite
