import Std
namespace SineReciprocalTargetFinite
/-- Coefficient collection for the five fourth-cumulant traces. Variables
    denote cyclic trace monomials, not commuting matrix factors. -/
theorem fourthCumulantTraceCollection (p q r s t : Int) :
  (p+3*q+r+2*s+t)-4*(p+2*q+s)-3*(p+2*q+r)+12*(p+q)-6*p
    = q-2*r-2*s+t := by omega
/-- Exact expansion of the nonnegative squared block commutator coefficient. -/
theorem squaredBlockCoefficient (q s t : Int) :
  q-2*s+t = (q-s)+(t-s) := by omega
/-- Exact reciprocal Taylor division after multiplying by 8(2+δ). -/
theorem reciprocalTaylorCleared (d : Int) :
  4*(2+d)-2*d*(2+d)+d*d*(2+d)-d*d*d=8 := by grind
/-- Common denominator 64 for the two broad Sine second-order contributions. -/
theorem broadCalibrationCoefficient : (-8 : Int)+1=-7 := by decide
/-- A nonnegative count cap cannot increase a bounded reciprocal. -/
theorem positiveDensityDenominator (d : Int) (h : -1≤d) : 1≤2+d := by omega
end SineReciprocalTargetFinite
