import Std
/- Finite arithmetic scaffolding for the eigenvalue depth-calculus.
   No claim that Anosov Egorov, cotangent trace limits, matrix majorization,
   or weak convergence are mechanized here. -/
namespace BGS.NativePlanckContactResonanceFinite

/-- Translating all label pairs introduces precisely N² copies of each offset. -/
theorem equalOffsetMultiplicity (n w : Nat) :
    n^2*w = n*(n*w) := by grind

/-- Difference coordinates of a periodic convolution. -/
theorem centeredContactDifference (x y v : Int) :
    (x+v)-(y+v)=x-y := by grind

/-- Exact ordinary Gram square completion on each periodic lift. -/
theorem gaussianConvolutionSquare (x y : Int) :
    2*(x^2+(y-x)^2)=y^2+(2*x-y)^2 := by grind

/-- Adjugate area for the product of two centered Gaussians. -/
theorem twoEndedGaussian (a b c d : Int) :
    (1+a^2+c^2)*(1+b^2+d^2)-(a*b+c*d)^2 =
       1+a^2+b^2+c^2+d^2+(a*d-b*c)^2 := by grind

/-- Polar contraction telescoping begins with 1-(1-b)^2. -/
theorem contractionDifference (b : Int) :
    1-(1-b)^2=2*b-b*b := by grind

/-- A common reciprocal tuple angle is preserved in the ratio r vs 1/r
    whereas complex inversion reverses phase. -/
theorem reciprocalPhaseCrossTerms (a b c d : Int) :
    (a+c)*(b+d)-(a-c)*(b-d)=2*(a*d+c*b) := by grind

/-- Passing from log-depth at one step to the square at m steps. -/
theorem eigenDepthPower (m x : Int) : (m*x)^2=m^2*x^2 := by grind

/-- Constant scalar label subtraction after denominator n is cleared. -/
theorem markScalarShift (n b : Int) :
    (n+1)-b=n-(b-1) := by grind

/-- Uniform radial shift costs only the cross and squared mean. -/
theorem centeredLogSquare (s a : Int) :
    (s-a)^2=s^2-2*a*s+a^2 := by grind

/-- The area determinant of higher powers has a reciprocal stable direction. -/
theorem areaMatrixProduct (a b c d e f g h : Int) :
    (a*e+b*g)*(c*f+d*h)-(a*f+b*h)*(c*e+d*g) =
      (a*d-b*c)*(e*h-f*g) := by grind

/-- First two terms of 2 Li2(1/2), in sixteenths, already exceed one. -/
theorem strictlyPositiveCenteredBudget : (2*(8+1):Nat)>16 := by decide

/-- Largest-eigenvalue control alone cannot replace whole rank weights. -/
theorem aggregateGuard :
    (2+2 : Nat)=4 ∧ (2^2+2^2 : Nat)<4^2 := by decide

end BGS.NativePlanckContactResonanceFinite
