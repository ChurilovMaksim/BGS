import Std
-- Exact rank-one optical coefficient (u on the unit circle, real/imag coords).
theorem opticalUnit (x y : Int) (h : x*x+y*y=1) :
  2*(x-1)+(x-1)*(x-1)+y*y=0 := by grind
-- The complete scattering Ward converts k+l−2min into the absolute gap.
theorem opticalGap (k l : Int) :
  k+l-2*min k l = max (k-l) (l-k) := by
  omega
-- Factorization identity behind inverse-norm moment denominator.
theorem inverseNormDenominator (lambda : Int) :
  (1-lambda)*(1-2*lambda)=1-3*lambda+2*lambda^2 := by grind
#print axioms opticalUnit
#print axioms opticalGap
#print axioms inverseNormDenominator
