import Std
/-! Bounded kernels only. No analytic or asymptotic results are formalized. -/
namespace FrozenNativePort
theorem fourthCumulant : (9:Rat)-3=6 := by decide +kernel
theorem projectorVarianceCap (r d : Int) (h:d≤r) : 2*r+6*d≤8*r := by omega
theorem varianceChange (V A B : Int) (h:V=A+B) (k:0≤B) : A≤V := by omega
theorem singleBlockCentered : (1:Rat)/41-1/41=0 := by decide +kernel
theorem unequalBlocksTrace :
  8*((1:Rat)/8-1/41)+33*(1/33-1/41)=1 := by decide +kernel
theorem dirichletQuadraticMean : (1:Rat)/(1+1/41)=41/42 := by decide +kernel
theorem unitComponentDensity : 8*(1+(1:Rat)/40)/(41/5)=1 := by decide +kernel
theorem strictArcLeak : (29:Rat)/212-3/16/(314/100)>77/1000 := by decide +kernel
theorem mixedVarianceFloor : ((77:Rat)/1000)^2/4=5929/4000000 := by decide +kernel
#print axioms fourthCumulant
#print axioms projectorVarianceCap
#print axioms varianceChange
#print axioms singleBlockCentered
#print axioms unequalBlocksTrace
#print axioms dirichletQuadraticMean
#print axioms unitComponentDensity
#print axioms strictArcLeak
#print axioms mixedVarianceFloor
end FrozenNativePort
