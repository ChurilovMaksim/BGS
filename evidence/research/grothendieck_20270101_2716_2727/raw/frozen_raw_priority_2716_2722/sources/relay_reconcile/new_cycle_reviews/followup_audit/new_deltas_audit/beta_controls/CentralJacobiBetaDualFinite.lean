import Lean
/-! Bounded rational algebra for central cyclic-Jacobi Beta duality. Not a
formalization of the phase integral, Dirichlet law, analytic continuation,
full reflected hierarchy or weak spectral limit. -/
namespace Bgs.CentralJacobiBetaDualFinite

theorem momentDenominatorCancel (n k l c : Rat) (hn : n ≠ 0) (_hk : k ≠ 0) (_hl : l ≠ 0) :
  (n/(k*l))*(c/n) = c/(k*l) := by grind

theorem cayleyDenominator (z f : Rat) :
  1+(1-z)*((f-1)/2) = ((1+z)+(1-z)*f)/2 := by grind

theorem twoSidedNumerator (x y b c : Rat) :
  (1-x)*(1-y)+b*x*(1-y)+c*y*(1-x)=
  1+(1-b-c)*x*y-(1-b)*x-(1-c)*y := by grind

theorem shiftedQuadraticAtMax (m n r : Rat) :
  m^2-(1+(m+n-1)*r^2)*m+m*n*r^2=m*(m-1)*(1-r^2) := by grind

theorem factorFromQuadratic (K A b c x y : Rat) (hK : K ≠ 0)
    (hxy : K*K - A*K + b*c*x*y = 0) :
  K*(1-b*x/K)*(1-c*y/K)=A-b*x-c*y := by grind

theorem PoissonRealPart (B C P : Rat) :
  1+B*((P-1)/2)+C*((P-1)/2)=1-(B+C)/2+((B+C)/2)*P := by grind

theorem radialDerivativeNumerator (s p : Rat) :
  (1-s+s*p)+(p-1)*(1-s)=p := by grind

theorem simplexDirectionDeterminant (u v : Rat) :
  u*(1-0)-v*(0-1)+(1-u-v)*(1-0)=1 := by grind

#print axioms momentDenominatorCancel
#print axioms cayleyDenominator
#print axioms twoSidedNumerator
#print axioms shiftedQuadraticAtMax
#print axioms factorFromQuadratic
#print axioms PoissonRealPart
#print axioms radialDerivativeNumerator
#print axioms simplexDirectionDeterminant
end Bgs.CentralJacobiBetaDualFinite
