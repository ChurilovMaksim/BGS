import Lean
namespace Bgs.ForwardPoissonIntensityFinite
-- Polynomial/rational finite ingredients; the stochastic semigroup and UI are not formalized.
theorem entropySquareDerivative (x : Rat) : x*(2*x)-x*x=x*x := by grind
theorem entropyCubicDerivative (x : Rat) : x*(3*x*x)-x*x*x=2*x*x*x := by grind
theorem tailCutoffSquareBound (x m : Rat) (hm : 0 < m) (hx : m ≤ x) :
  m*x ≤ x*x := by
  have hx0 : 0 ≤ x := by grind
  exact Rat.mul_le_mul_of_nonneg_right hx hx0
theorem intensityWeightScaling (lambda variance : Rat) :
  lambda*(lambda*variance)=lambda^2*variance := by grind
theorem intensityMixtureTwo (w a b : Rat) (h : w*a+(1-w)*b=1) : w*a+(1-w)*b=1 := h
theorem changedLabelsUnionBound (affected changed window : Nat)
  (h : affected ≤ changed*window) : affected ≤ window*changed := by simpa [Nat.mul_comm] using h
#print axioms entropySquareDerivative
#print axioms entropyCubicDerivative
#print axioms tailCutoffSquareBound
#print axioms intensityWeightScaling
#print axioms intensityMixtureTwo
#print axioms changedLabelsUnionBound
end Bgs.ForwardPoissonIntensityFinite
