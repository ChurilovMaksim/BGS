import Lean
/-! Finite algebra for the forward root-gauge argument. The BV pushforward,
weak-L1 estimates, Brownian/Gaussian kernel tails and asymptotic weak law
are analytic and not claimed formalized. -/
namespace Bgs.RootGaugeForwardFinite

/-- Completing squares absorbs the escaped linear Hilbert gauge. -/
theorem shiftSquare (z w x y u s : Rat) :
  (z-x-s*u)*(z-x-s*u)-(w-y-s*u)*(w-y-s*u) =
  (z-x)*(z-x)-(w-y)*(w-y)-2*s*u*(z-w)+2*s*u*(x-y) := by grind

/-- Tangent subtraction coordinate identity, denominator-cleared. -/
theorem tangentSubtract (a d h b : Rat) (hRel : b*(1+h*a*d)=a-d) :
  b-(a-d)=-(h*a*d)*b := by grind

/-- Regularized inverse tail difference numerator. -/
theorem regularizedTail (a H : Rat) :
  a*(1+a*a)-a*(H*H+a*a)=a*(1-H*H) := by grind

/-- Forward local tangent derivative algebra under the half-angle scaling. -/
theorem tangentMetricNumerator (a h : Rat) :
  4*(1+(h*a/2)*(h*a/2))=4+h*h*a*a := by grind

/-- Uniform degree-one root shift variation splits into smooth and jump parts. -/
theorem pushforwardErrorBudget (s a b : Rat) (hs : 0≤s) (_ha : 0≤a) (hb : 0≤b) :
  s*a+s*b=s*(a+b) ∧ s*a≤s*(a+b) := by
  have h : 0 ≤ s*b := Rat.mul_nonneg hs hb
  grind

#print axioms shiftSquare
#print axioms tangentSubtract
#print axioms regularizedTail
#print axioms tangentMetricNumerator
#print axioms pushforwardErrorBudget
end Bgs.RootGaugeForwardFinite
