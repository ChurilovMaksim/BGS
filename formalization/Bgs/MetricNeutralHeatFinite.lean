import Lean

/-! Bounded exact rational algebra used in the Lyapunov metric, neutral
quadratic phase and heat-kernel comparisons. The full analytic theorems
and finite matrix structures are not asserted formalized here. -/
namespace Bgs.MetricNeutralHeatFinite

theorem steinScaled (r l B Bnext C k : Rat)
    (h : r*Bnext=B-C) :
    r*(2*l+B-(2*l*k+Bnext)) =
      2*l*r*(1-k)+C-(1-r)*B := by grind

theorem bilateralLinear (a c e : Rat) (ha : 0 ≤ a)
    (hc : 0 ≤ c) :
    1+e-a*c ≤ 1+e+a*c := by
  have hp := Rat.mul_nonneg ha hc
  grind

theorem localMetricConstant :
    (1/2000 : Rat)/3-196*(1/2000)^2 ≥ (1/2000 : Rat)/6 := by grind

theorem projectionConstant : (1/2 : Rat)-(1/2000 : Rat) ≥ 1/3 := by grind

theorem neutralQuotient (x u v w : Rat) (h : x^2-6*x+1=0) :
    (u-6*v+w)*x = u*x-v*x^2+w*x-v := by grind

theorem quadraticPair (p z : Rat) :
    (p+z/2)^2-(p-z/2)^2=2*p*z := by grind

theorem squareCompleteScaled (d x w inv : Rat) (h : d*inv=1) :
    2*x*w-d*w^2 = -d*(w-inv*x)^2+inv*x^2 := by grind

theorem braidCross (a b c d : Rat) :
    (a+b)*(c+d)+(a-b)*(c-d)=2*a*c+2*b*d := by grind

#print axioms steinScaled
#print axioms bilateralLinear
#print axioms localMetricConstant
#print axioms projectionConstant
#print axioms neutralQuotient
#print axioms quadraticPair
#print axioms squareCompleteScaled
#print axioms braidCross
end Bgs.MetricNeutralHeatFinite
