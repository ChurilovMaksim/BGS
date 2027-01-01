import Std
/-! Exact finite arithmetic kernels for lazy powers, covariance normalization and generator coarea. -/
namespace EndogenousHamiltonianDiffusionFinite

theorem lazySquareFactor (x : Rat) : 1-x*x=(1-x)*(1+x) := by grind
theorem lazyPowerSuccFactor (x z : Rat) : 1-x*z=(1-z)+z*(1-x) := by grind
theorem chordSquareScalar (x y : Rat) : (x-y)*(x-y)=x*x+y*y-2*x*y := by grind
theorem symmetricOffDiagonalCount (a b : Rat) (h : a=b) : a+b=2*a := by grind
theorem mixedVariance (s t u v : Rat) (h1 : s+t=1) (h2 : u=v) : s*u+t*v=u := by grind
theorem covarianceProbability (p q : Rat) (h : p+q=1) : p*p+2*p*q+q*q=1 := by grind
end EndogenousHamiltonianDiffusionFinite
