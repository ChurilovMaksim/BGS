import Std
/-! Finite algebraic kernels for independent covariance transport and mixed growing layers. -/
namespace GrowingLieCovarianceLayerFinite
/-- Bilinear coupling telescopes one changed input at a time. -/
theorem independentCouplingDifference (a b c d : Rat) :
  a*b-c*d=(a-c)*b+c*(b-d) := by grind
/-- Refreshing a normalized flat moment then mixing it stays at the same value. -/
theorem flatVarianceMixture (a b : Rat) (h1 : a=1) (h2 : b=1) : (a+b)/2=1 := by grind
/-- A two-layer mixture contains the old and new laws with their exact weights. -/
theorem twoLayerMixture (a b c : Rat) : ((a+b)/2+c)/2=a/4+b/4+c/2 := by grind
/-- Four independent covariance blocks, the positivity comparison is read coefficientwise. -/
theorem bilinearMixedFactors (a b c d : Rat) : ((a+b)/2)*((c+d)/2)=(a*c+a*d+b*c+b*d)/4 := by grind
/-- The noncommuting square comparison uses this scalar parallelogram identity. -/
theorem squaredDifferenceVariance (a b : Rat) : 2*a*a+2*b*b-(a-b)*(a-b)=(a+b)*(a+b) := by grind
end GrowingLieCovarianceLayerFinite
