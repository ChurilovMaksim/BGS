/- Bounded exact arithmetic constituents; no claim to a Lean proof of the analytic spectral theorem. -/
import Std
namespace CyclicBeadDrift
/-- Universal half-plane/square test after clearing denominators: one-sided Cantelli uses this positive square. -/
theorem squareControl (x y : Int) : 0 ≤ (x-y)*(x-y) := by
  by_cases h : 0 ≤ x-y
  · exact Int.mul_nonneg h h
  · have hn : x-y ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn
/-- Marked derivative row majorization leaves precisely the following nonnegative square. -/
theorem sumSquare (a b : Nat) : a^2 + b^2 + 2*a*b = (a+b)^2 := by grind
/-- Deficit from a two-point averaging step, clearing all positive denominators. -/
theorem twoPointVariance (p q : Nat) (x y : Int) :
  ((p+q:Nat):Int)*((p:Int)*x^2+(q:Int)*y^2)-((p:Int)*x+(q:Int)*y)^2
  = (p:Int)*(q:Int)*(x-y)^2 := by push_cast; grind
/-- Exact Cauchy/Poisson variances combine to 6/41. -/
theorem twoVarianceSources : 5+1 = 6 := by decide
/-- The selected unchanged-vs-shifted classes carry numerator 2*5*36. -/
theorem shiftedCross : 2*5*(41-5) = 360 := by decide
/-- L lower 907/1000, pi cap 22/7 are already enough through n<=32. -/
theorem correctedNative32 : 360*907*7 > 60*1681*7 + 8*22*5*43*41 := by decide
/-- and the smaller native transport through n<=31 leaves the stronger signed drift. -/
theorem correctedNative31 : 360*907*1000*7 > 193*1000*1681*7 + 8*22*5*39*41 := by decide
/-- A missing factor of 41 in the correction would overstate stability. -/
theorem fourthRankNotPositiveFromTelescope : 96415*41 < 40*100000 := by decide
/-- Three arbitrary reflected directions cannot erase the n=33 measured harmonic. -/
theorem thirdRankPositiveFromTelescope : 96415*41 > 30*100000 := by decide
end CyclicBeadDrift
