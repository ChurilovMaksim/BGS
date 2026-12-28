import Lean

/-! Finite rational Gaussian moment and transport budget identities only.
This does not formalize native TRACE1380, Schatten inequalities, or spectral transport. -/
namespace Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite

/-- The order-four two-coordinate Gaussian integration trace defect. -/
theorem fourthTraceDefect (a b c x y : Rat) :
    ((a*a+b*b)*x*x+(b*b+c*c)*y*y)-(a*a*x*x+c*c*y*y+2*b*b*x*y)
      = b*b*(x-y)*(x-y) := by grind

/-- The scalar AM-GM polynomial kernel in that exact trace defect. -/
theorem twoPointYoungCleared (x y : Rat) :
    x*x+y*y-2*x*y=(x-y)*(x-y) := by grind

/-- Sum of the positionwise squared deviations is centered. -/
theorem centeringIdentity (x y : Rat) :
    (x-(x+y)/2)+(y-(x+y)/2)=0 := by grind

/-- Rearrangement of the exact source count exponent condition. -/
theorem transportSourceThreshold (p s k : Rat) :
    p*(s+1-k)-(k*(s-1)+1)=s*(p-k)-(k-1)*(p-1) := by grind

/-- The time-average perturbation error and old average budget add. -/
theorem transportAdditiveBudget (x y a b : Rat) (h1 : x≤y+b) (h2 : y≤a) :
    x≤a+b := by grind

/-- Fixed s=2r gives twice the logarithmic exponent, so the common
subcritical b exponent a<1/2 is sufficient independently of r. -/
theorem logarithmicExponent (r a : Rat) (hr : 0<r) (ha : 2*a<1) :
    2*r*a<r := by
  have h := Rat.mul_lt_mul_of_pos_left ha hr
  grind

end Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite
#print axioms Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite.fourthTraceDefect
#print axioms Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite.twoPointYoungCleared
#print axioms Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite.centeringIdentity
#print axioms Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite.transportSourceThreshold
#print axioms Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite.transportAdditiveBudget
#print axioms Bgs.NativeIndependentGeneratorPhaseAllOrderLogTransportFinite.logarithmicExponent
