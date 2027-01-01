import Lean
/-! Explicit rational exponent checks and two-sided finite denominator/Jensen
    bounds for the polynomial count-variance Palm-Huber extension. This is
    only a bounded algebraic kernel, not formalized analytic uniqueness. -/
namespace Bgs.HuberPolynomialTailFinite

def v : Rat := 1/16
def q : Rat := 5/4
def eta : Rat := (q-1-v)/2
def a : Rat := 1/16
def b : Rat := 3/4

theorem etaExact : eta = 3/32 := by simp only [eta, q, v] <;> grind

theorem nearbyMoment : 2*q < 3-v := by simp only [q, v] <;> grind

theorem rowMoment : 0 < eta ∧ 1 < q ∧ q < 2-v := by simp only [eta, q, v] <;> grind

theorem localization : v-2*a < 0 := by simp only [v, a] <;> grind

theorem broadTailExponent : a-b*eta = -(1/128 : Rat) := by simp only [eta, q, v, a, b] <;> grind

theorem interiorTailExponent : 2*a-b/2 = -(1/4 : Rat) := by simp only [a, b] <;> grind

theorem boundaryFluxExponent : 2*a+b-1 = -(1/8 : Rat) := by simp only [a, b] <;> grind

theorem gapScaleDominance : v/2 < a := by simp only [v, a] <;> grind

theorem exactVariance (s t x y : Rat) :
  (s+t)*(s*x^2+t*y^2)-(s*x+t*y)^2 = s*t*(x-y)^2 := by grind

#print axioms etaExact
#print axioms nearbyMoment
#print axioms rowMoment
#print axioms localization
#print axioms broadTailExponent
#print axioms interiorTailExponent
#print axioms boundaryFluxExponent
#print axioms gapScaleDominance
#print axioms exactVariance
end Bgs.HuberPolynomialTailFinite
