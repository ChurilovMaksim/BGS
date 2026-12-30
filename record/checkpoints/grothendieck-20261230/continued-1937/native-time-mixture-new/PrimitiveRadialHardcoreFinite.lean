import Lean
/-! Finite algebra for the strictly primitive radial hard-core selected-pair transfer.
The graph recursion analytic log estimates, block-code combinatorics, genuine
orbit deletion and heated radial asymptotics are not formalized. -/
namespace Bgs.PrimitiveRadialHardcoreFinite

/-- Independent-set recurrence after denominator clearing of the ratio. -/
theorem ratioRecurrence (I I0 I1 z Q : Rat) (hI : I=I0+z*I1) (hQ : I1=Q*I0) :
  I=(1+z*Q)*I0 := by grind

/-- Exact exclusion of simultaneous activity on one edge. -/
theorem singleEdgeExclusion (x y : Rat) :
  (1+x)*(1+y)-(1+x+y)=x*y := by grind

/-- Edge contribution vanishes unless both activities are nonzero. -/
theorem edgeZero (x y : Rat) (h : x=0 ∨ y=0) : x*y=0 := by grind

/-- Complex ratio recursion difference for the activity correction. -/
theorem ratioDelta (z Q : Rat) : (1+z*Q)-(1+z)=z*(Q-1) := by grind

/-- Three-bin stop-loss rewriting with mass one, simplest exact finite example. -/
theorem lowerStoploss (u v a b c : Rat) (hm : a+b+c=1) :
  a*v+b*u+c*u=u-a*(u-v) := by grind

/-- Projected coefficient recovery factor splits across both shores. -/
theorem quadraticRecovery (r x y : Rat) : (r*x)*(r*y)=(r*r)*(x*y) := by grind

#print axioms ratioRecurrence
#print axioms singleEdgeExclusion
#print axioms edgeZero
#print axioms ratioDelta
#print axioms lowerStoploss
#print axioms quadraticRecovery
end Bgs.PrimitiveRadialHardcoreFinite
