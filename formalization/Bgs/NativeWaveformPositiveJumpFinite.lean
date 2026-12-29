import Lean

/-! Finite real/complex localization algebra and the scalar Laplace
    and cumulant coefficients. Not a formalization of stochastic
    replacement, positive operator bounds, tail limits, or the native pin. -/
namespace Bgs.NativeWaveformPositiveJumpFinite

theorem pairLocalization (a b k : Rat) :
  2*a*b*k = a^2*k+b^2*k-(a-b)^2*k := by grind

theorem complexConjugateReal (a b c d : Rat) :
  (a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind

theorem thirdPositiveMode (a t : Rat) :
 (15-3*3+3*1-1)*t^3 + 3*a^2*t*(3-1) = 8*t^3+6*t*a^2 := by grind

theorem centralPlusPoissonVariance (a t : Rat) :
  16*t^3*(2*t^2+a^2)=8*t^3*(2*t)^2+2*a^2*(2*t)^3 := by grind

theorem leftLaplaceDerivative (x : Rat) : (x-1)*(1+x)+1=x^2 := by grind

theorem gaussianLowerTailEnergy (a t z : Rat) :
 z^2*t^2+z^2*a^2/2=z^2*(2*t^2+a^2)/2 := by grind

theorem normalizedTraceDirection (A t p n : Rat) (h : A=t*p) :
 n*A=n*t*p := by grind

end Bgs.NativeWaveformPositiveJumpFinite
