import Lean

/-! Bounded real-rational and scalar bookkeeping only. Native vector trajectories,
operator Frobenius norms, spectral calculus and holonomy moment bounds are imported
analytic inputs, not formalized by these finite checks. -/
namespace Bgs.HsSignedInsertionFinite

theorem quadraticDefect (a b : Rat) :
  (a*a+b*b)-2*(a*b)=(a-b)^2 := by grind

theorem lazyDefect (r : Rat) :
  1-(1+r)/2=(2-2*r)/4 := by grind

theorem powerStepAlgebra (x y : Rat) :
  1-x*y=(1-x)+x*(1-y) := by grind

theorem powerStepGap (x y : Rat) :
  (1-x)+(1-y)-(1-x*y)=(1-x)*(1-y) := by grind

theorem threeBlockIterationAlgebra (a M q : Rat) :
 M+q*(M+q*(M+q*a)) = M*(1+q+q^2)+q^3*a := by grind

theorem arithmeticMeanSquareGap (a b : Rat) : a*a+b*b-2*a*b=(a-b)^2 := by grind

#print axioms quadraticDefect
#print axioms lazyDefect
#print axioms powerStepAlgebra
#print axioms powerStepGap
#print axioms threeBlockIterationAlgebra
#print axioms arithmeticMeanSquareGap
end Bgs.HsSignedInsertionFinite
