import Lean

/-! Finite algebraic controls for the derivative-sensitive detector proof.
Gaussian convolution, scaled Egorov and infinite shell estimates are analytic. -/
namespace Bgs.NativeDerivativeSensitiveCoherentDispersionFinite

/-- The noncommuting partition uses positive Cauchy bounds across shells;
this is the corresponding exact two-term scalar identity. -/
theorem twoTermCauchyDefect (a b c d : Int) :
 (a^2+c^2)*(b^2+d^2)-(a*b+c*d)^2=(a*d-b*c)^2 := by grind

theorem twoTermCauchy (a b c d : Int) :
 (a*b+c*d)^2 ≤ (a^2+c^2)*(b^2+d^2) := by
 have h := twoTermCauchyDefect a b c d
 have h0 : 0 ≤ (a*d-b*c)^2 := by
  by_cases hh : 0≤a*d-b*c
  · exact Int.pow_nonneg hh
  · have hneg : 0≤-(a*d-b*c) := by omega
    have hp : 0≤(-(a*d-b*c))^2 := Int.pow_nonneg hneg
    grind
 grind

/-- Normalized trace coefficient uses two exact N factors from the frame
and the normalized trace, not one. -/
theorem frameCoefficientCount (n : Nat) : n*n=n^2 := by grind

/-- A translated deck midpoint phase cancellation identity. -/
theorem shiftedGaussianMidpoint (x k l n : Int) :
 2*x+k = 2*x+(k+l*n)-l*n := by grind

/-- The squared norm term used by the direct Gaussian self-tail estimate. -/
theorem gaussianSquareIdentity (x d : Int) :
 2*(x^2+(x+d)^2)=(2*x+d)^2+d^2 := by grind

end Bgs.NativeDerivativeSensitiveCoherentDispersionFinite

#print axioms Bgs.NativeDerivativeSensitiveCoherentDispersionFinite.twoTermCauchyDefect
#print axioms Bgs.NativeDerivativeSensitiveCoherentDispersionFinite.twoTermCauchy
#print axioms Bgs.NativeDerivativeSensitiveCoherentDispersionFinite.frameCoefficientCount
#print axioms Bgs.NativeDerivativeSensitiveCoherentDispersionFinite.shiftedGaussianMidpoint
#print axioms Bgs.NativeDerivativeSensitiveCoherentDispersionFinite.gaussianSquareIdentity
