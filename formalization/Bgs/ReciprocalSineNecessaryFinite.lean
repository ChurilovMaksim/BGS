import Lean

/-! Finite algebraic kernels for the reciprocal-energy necessary Sine-two
criterion. No harmonic-analysis, limit, or probabilistic assertion is formalized. -/
namespace Bgs.ReciprocalSineNecessaryFinite

/-- The factor four in the radial Laplace-integral normalization. -/
theorem radialDenominator (n m : Rat) : (n+2*m)^2 = 4*(n/2+m)^2 := by grind

/-- Poisson kernel numerator after completing the real-part identity. -/
theorem poissonNumerator (r c : Rat) :
  (1-2*r*c+r*r)+2*(r*c-r*r)=1-r*r := by grind

/-- Imaginary logarithmic derivative, after multiplying by the positive denominator. -/
theorem derivativeNumerator (r c : Rat) :
  -2*(r*c-r*r)=(1-2*r*c+r*r)-(1-r*r) := by grind

/-- Sum of the logarithmic derivatives over the N roots. -/
theorem integratedDiscrepancy (n d p : Rat) (h : p=n+2*d) :
  -d=(n-p)/2 := by grind

/-- Positive and negative harmonic data of a zero-mean real logarithm. -/
theorem zeroMeanSplit (a b : Rat) (h : a-b=0) : a+b=2*b := by grind

/-- At alpha=1/2 the Herglotz fractional-power sector inequality has this
finite squared form: Re(w^2)>=0 forces |w|^2<=2 Re(w)^2. -/
theorem squareRootSector (x y : Rat) (h : 0≤x*x-y*y) :
  x*x+y*y≤2*x*x := by grind

/-- Complementary Bernoulli variance normalization. -/
theorem bernoulliVariance (p : Rat) : p*(1-p)=p-p*p := by grind

/-- Numerator of the positive two-Cauchy kernel after clearing denominators. -/
theorem twoCauchyNumerator (a t : Rat) :
  4*a*(4*a*a+t)-4*a*(a*a+t)=12*a*a*a := by grind

end Bgs.ReciprocalSineNecessaryFinite
