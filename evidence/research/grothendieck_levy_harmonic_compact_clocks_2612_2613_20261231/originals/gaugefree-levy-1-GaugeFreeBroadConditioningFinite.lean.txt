import Lean

/-! Finite rational algebra only. The principal value, weak law, ergodic density
and conditioning theorem remain analytic. -/
namespace Bgs.GaugeFreeBroadConditioningFinite

theorem productIncrement (F f dF df : Rat) :
  (F+dF)*(f+df)-F*f = F*df+f*dF+dF*df := by grind

theorem numerator (x y b u : Rat) :
  (u-x)^2+(b+y)^2-(u^2+b^2) = -2*x*u+x^2+y^2+2*b*y := by grind

theorem evenPart (x c y b : Rat) (_h : y*y+b*b ≠ 0) :
  (-2*x*y+c)/(y*y+b*b)+(-2*x*(-y)+c)/((-y)*(-y)+b*b)=2*c/(y*y+b*b) := by grind

theorem squaredNumerator (x c y : Rat) :
  (-2*x*y+c)^2+(-2*x*(-y)+c)^2=8*x*x*y*y+2*c*c := by grind

#print axioms productIncrement
#print axioms numerator
#print axioms evenPart
#print axioms squaredNumerator
end Bgs.GaugeFreeBroadConditioningFinite
