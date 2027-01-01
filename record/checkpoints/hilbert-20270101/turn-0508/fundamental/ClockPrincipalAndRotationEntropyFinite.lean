import Lean

/-! Finite algebraic verification of alias-band kinetic and Schur-entropy normalization steps.
The analytic theta, stochastic, spectral, and limiting arguments are in the independently reviewed sources. -/
namespace Bgs.ClockPrincipalAndRotationEntropyFinite

theorem aliasCasimir (r s k N d : Int) (h : r+k=s+N*d) :
  (r+k)^2-s^2+(s-k)^2-r^2=2*k*N*d := by grind

theorem clockLiftCost (r N d : Int) : (r+N*d)^2-r^2=N*(N*d^2+2*r*d) := by grind

theorem clockResidueOddProgression (M j : Int) : (2*M+1)+2*(-M+j)=2*j+1 := by grind

theorem clockBottomOddProgression (M j : Int) : (2*M+1)-2*(M-j)=2*j+1 := by grind

theorem clockDiagonalShift (m j N : Int) : N*((m+j)-m)=N*j := by grind

theorem firstBandVariance (N k q : Rat) : N-((N-k)+k*q)=k*(1-q) := by grind

theorem lowModeThermalTerm (q : Rat) (h : q≠1) : q*(1-q)/(1-q)=q := by grind

theorem strongSzegoSquare (j c m : Rat) (h : j≠0) : j*(c^2)-2*c*m+(m/j)^2*j=j*(c-m/j)^2 := by
  grind

theorem thermalDerivativeConversion (a k : Rat) (h : a≠0) : (8*a*k)/(16*a^2)=k/(2*a) := by
  grind

theorem gaussianCentralCovarianceCancellation (v h : Rat) : v+(1-v)*(1-h)-(1-v) = v+h*v-h := by grind

#print axioms aliasCasimir
#print axioms clockLiftCost
#print axioms clockResidueOddProgression
#print axioms clockBottomOddProgression
#print axioms clockDiagonalShift
#print axioms firstBandVariance
#print axioms lowModeThermalTerm
#print axioms strongSzegoSquare
#print axioms thermalDerivativeConversion
#print axioms gaussianCentralCovarianceCancellation
end Bgs.ClockPrincipalAndRotationEntropyFinite
