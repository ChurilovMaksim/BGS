import Lean

/-! Finite real algebra for the reciprocal Hardy near-minimum inverse.
Analytic Hardy-space convergence, boundary log UI and weak limit are not formalized. -/
namespace Bgs.ReciprocalClockMinimumFinite

/-- The determinant of the real-linear map w ↦ w−ζ conjugate(w). -/
theorem realLinearDet (a b : Rat) : (1-a)*(1+a)-b*b = 1-a*a-b*b := by grind

/-- Exact clock solves the constant part of the linear real-conjugate equation. -/
theorem clockRealPart (a b : Rat) :
  (1-a)*(1+a)-b*b=1-a*a-b*b := by grind

theorem clockImagPart (a b : Rat) :
  -b*(1+a)+(1+a)*b=0 := by grind

/-- Recover both coordinates by the adjugate before dividing by the positive determinant. -/
theorem recoverReal (a b x y : Rat) :
  (1+a)*((1-a)*x-b*y)+b*(-b*x+(1+a)*y)=(1-a*a-b*b)*x := by grind

theorem recoverImag (a b x y : Rat) :
  b*((1-a)*x-b*y)+(1-a)*(-b*x+(1+a)*y)=(1-a*a-b*b)*y := by grind

/-- Lower determinant positivity is immediate for a strictly interior ζ. -/
theorem positiveDet (a b : Rat) (h : a*a+b*b<1) : 0<1-a*a-b*b := by grind

/-- Convergence of positive-part means is inherited from equal zero logarithmic means. -/
theorem logMeanSplit (up un cp cn : Rat) (hu : up-un=0) (hc : cp-cn=0) :
  up-cp=un-cn := by grind

end Bgs.ReciprocalClockMinimumFinite
