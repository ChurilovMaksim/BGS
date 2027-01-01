import Lean

/-! Exact algebra supporting Gaussian attenuation and the subcritical
rooted second-moment exponent. Analytic probability limits are written in
the companion source, not claimed mechanically formalized here. -/
namespace Bgs.CommonPhaseGaussianPressureFinite

theorem conjugateAttenuationReal (x y u v s t : Rat) :
    (x*u+y*v)*s - (y*u-x*v)*t = x*(u*s+v*t)+y*(v*s-u*t) := by
  grind

theorem complexVariance (u v c : Rat) (h : u^2+v^2+c^2=1) :
    (u^2+v^2)+c^2=1 := by grind

theorem conditionalExponent (d r e : Rat) (h : r^2+e^2=1) :
    (0:Rat)-d^2+d^2*e^2=(0:Rat)-(d*r)^2 := by grind

theorem rootedExponent (c delta : Rat) :
    2*c^2-(2*c-delta)^2/4=c^2+c*delta-delta^2/4 := by grind

theorem exponentMargin (c delta : Rat) (hc : c^2 < 1)
    (hd : c*delta ≤ (1-c^2)/2) :
    c^2+c*delta < 1 := by grind

theorem varianceChangeOfMeasure (h c d : Rat) :
    (2*c*h+2*c*(h-d))-(2*c)*h=2*c*(h-d) := by grind

theorem boundedSquareLoss (m a b : Rat) (ha : a ≤ m) (_hb : b ≤ a) :
    m-b ≥ a-b := by grind

theorem shellCosBound (u q : Rat) :
    (u*q)^2/4+u^2*q/4=u^2*q*(q+1)/4 := by grind

#print axioms conjugateAttenuationReal
#print axioms complexVariance
#print axioms conditionalExponent
#print axioms rootedExponent
#print axioms exponentMargin
#print axioms varianceChangeOfMeasure
#print axioms boundedSquareLoss
#print axioms shellCosBound
end Bgs.CommonPhaseGaussianPressureFinite
