import Std
/-! Finite algebraic kernels for independent normalized endpoint factors. -/
namespace NormalizedAuxiliaryEnvelopeFinite
/-- Two independent probability factors normalize after integrating the auxiliary variables. -/
theorem twoProbabilityProducts (a b c d : Rat) (h1 : a+b=1) (h2 : c+d=1) :
  a*c+a*d+b*c+b*d=1 := by grind
/-- Product telescoping differences without multiplying q oscillatory phase factors. -/
theorem productDifference (a b c d : Rat) : a*c-b*d=(a-b)*c+b*(c-d) := by grind
/-- Three factors telescope through exactly one changed factor per term. -/
theorem threeProductDifference (a b c d f g : Rat) :
  a*c*f-b*d*g=(a-b)*c*f+b*(c-d)*f+b*d*(f-g) := by grind
/-- Summing local density envelopes over a finite parameter cover adds them, rather than duplicating factors globally. -/
theorem coverEnvelopeTwo (a b x : Nat) (hx : x≤a ∨ x≤b) : x≤a+b := by omega
/-- The probability normalization is retained by product integration on two-by-two endpoints. -/
theorem normalizedEndpoints (x y : Rat) : x*y+x*(1-y)+(1-x)*y+(1-x)*(1-y)=1 := by grind
end NormalizedAuxiliaryEnvelopeFinite
