import Std
/-! Exact weighted harmonic normalization and modular quadratic gauge kernels.
The growing-strip analytic theorem and joint Gaussian limit are analytic. -/
namespace Bgs.WeightedStretchedLogFilterFinite

theorem weightedNormalize (b m : Int) : b*b*b*(m*m)=b*(b*m)*(b*m) := by grind

theorem targetStripe (a : Int) : a*(-7)= -(7*a) := by omega

theorem aliasShift (b m K q t : Int) (h : b*m=q+K*t) : b*m-q=K*t := by omega

theorem scaledGaugeFirst (a x y : Int) : 3*(a*x)+4*(a*y)=a*(3*x+4*y) := by grind

theorem scaledGaugeSecond (a x y b : Int) : 2*(a*x)+3*(a*y)+a*b=a*(2*x+3*y+b) := by grind

theorem scalarQuadratic (a x y z w : Int) : (a*x)*(a*w)-(a*y)*(a*z)=a*a*(x*w-y*z) := by grind

theorem harmonicShift (a p q ell e : Int) :
  (ell-a*a*(p-q))*e+(p-q)*(a*a*e)=ell*e := by grind

end Bgs.WeightedStretchedLogFilterFinite
#print axioms Bgs.WeightedStretchedLogFilterFinite.weightedNormalize
#print axioms Bgs.WeightedStretchedLogFilterFinite.targetStripe
#print axioms Bgs.WeightedStretchedLogFilterFinite.aliasShift
#print axioms Bgs.WeightedStretchedLogFilterFinite.scaledGaugeFirst
#print axioms Bgs.WeightedStretchedLogFilterFinite.scaledGaugeSecond
#print axioms Bgs.WeightedStretchedLogFilterFinite.scalarQuadratic
#print axioms Bgs.WeightedStretchedLogFilterFinite.harmonicShift
