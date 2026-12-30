import Lean
/-! Finite algebra for the terminal Gaussian positive pair tilt.
Brownian motion, Doob transforms, sine expansions, Gaussian integration and
asymptotic TV bounds are analytic, not claimed formalized. -/
namespace Bgs.TerminalGaussianTiltFinite

/-- Centered Weyl-square telescoping increment in dimension. -/
theorem centeredCubeIncrement (n : Rat) :
  ((n+1)*((n+1)*(n+1)-1)-n*(n*n-1))/12 = n*(n+1)/4 := by grind

/-- Difference-square multitrace integrand. -/
theorem pairSquare (x y : Rat) : (x-y)*(x-y)=x*x-2*x*y+y*y := by grind

/-- Difference-fourth-power multitrace integrand. -/
theorem pairQuartic (x y : Rat) :
  (x-y)*(x-y)*(x-y)*(x-y)=x*x*x*x-4*x*x*x*y+6*x*x*y*y-4*x*y*y*y+y*y*y*y := by grind

/-- Leading tilted variance coefficient written by denominator clearing. -/
theorem quadraticPrecision (t v : Rat) (h : v*(1+t/12)=t) :
  v*(12+t)=12*t := by grind

/-- First radius cumulant correction from exact partition function. -/
theorem radiusFirst (n t d lam : Rat) (hd : d=24*lam) :
  n*(d*t)-n*(2*lam*t*t)=n*(d*t)*(1-t/12) := by grind

/-- Second radius cumulant correction from exact partition function. -/
theorem radiusSecond (n t d lam : Rat) (hd : d=24*lam) :
  n*(2*d*t*t)-n*(8*lam*t*t*t)=n*(2*d*t*t)*(1-t/6) := by grind

#print axioms centeredCubeIncrement
#print axioms pairSquare
#print axioms pairQuartic
#print axioms quadraticPrecision
#print axioms radiusFirst
#print axioms radiusSecond
end Bgs.TerminalGaussianTiltFinite
