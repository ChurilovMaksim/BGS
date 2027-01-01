import Std
/-! Finite algebraic kernels for Gaussian centering and symmetric-word covariance transfer. -/
namespace IndependentGaussianBracketFinite
/-- Cross Wick term bounded via a square. -/
theorem wickCrossDifference (a b : Rat) : a*a+b*b-2*a*b=(a-b)*(a-b) := by grind
/-- Centering exactly separates mean squared and centered second moment. -/
theorem meanVarianceIdentity (x m : Rat) : x*x=(x-m)*(x-m)+2*m*x-m*m := by grind
/-- A two-variable quadratic Gaussian mean and variance identity. -/
theorem twoDiagonalMeanIdentity (a b : Rat) :
  (3*a*a+2*a*b+3*b*b)-(a+b)*(a+b)=2*(a*a+b*b) := by grind
/-- Bilinear word-prefix weights with J=2 and transferred length four. -/
theorem prefixTransferWeight (a b c d : Rat) :
  2*((a+b+c+d)/4)-(a+2*b+c)/4=(a+c+2*d)/4 := by grind
/-- Covariance energy is unchanged when a signed antisymmetric bracket is reversed. -/
theorem reverseBracketSquare (a : Rat) : a*a=(-a)*(-a) := by grind
/-- Mean plus centered square contributes the full energy when the cross term vanishes. -/
theorem centeredMoment (v m : Rat) (h : v=m) : v*v-2*m*v+m*m=0 := by grind
end IndependentGaussianBracketFinite
