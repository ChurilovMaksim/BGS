import Lean

/-! Exact finite identities behind four-corner transfer cancellation, deck descent and arc precision.
This does not formalize symbolic Ruelle operators, infinite holonomy sums or W6 asymptotics. -/
namespace Bgs.W6PolynomialRadialResolutionFinite

/-- Only the trivial real deck period can be invariant under the native hyperbolic matrix. -/
theorem noDeckClass (a b : Rat) (h₁ : 3*a-2*b=a) (h₂ : -4*a+3*b=b) :
    a=0 ∧ b=0 := by grind

/-- Any exact vertex potential has zero oriented four-corner sum. -/
theorem coboundaryRectangle (a b c d : Rat) :
    (b-a)+(c-b)+(d-c)+(a-d)=0 := by grind

/-- Shared oriented boundary cancels when a temporal rectangle is subdivided. -/
theorem joinRectangles (a b c d e f g : Rat) :
    (a+b+c+d)+((-c)+e+f+g) = a+b+d+e+f+g := by grind

/-- An exactly antipodal four-corner obstruction forbids simultaneous maximum modulus. -/
theorem antipodalParallelogram (a b c d : Rat) :
    ((a+c)*(a+c)+(b+d)*(b+d))+((a-c)*(a-c)+(b-d)*(b-d)) =
         2*((a*a+b*b)+(c*c+d*d)) := by grind

theorem oneBranchLoss (a b c d : Rat)
    (hu : a*a+b*b≤1) (hv : c*c+d*d≤1) :
    (a+c)*(a+c)+(b+d)*(b+d)≤2 ∨ (a-c)*(a-c)+(b-d)*(b-d)≤2 := by
  have he := antipodalParallelogram a b c d
  grind

/-- A positive Markov branch probability propagates a known deficit to the complete average. -/
theorem propagateCylinderLoss (p eps inner outer : Rat)
    (hp : 0 ≤ p) (hinner : inner ≤ 1-eps)
    (ho : outer ≤ (1-p)+p*inner) : outer ≤ 1-p*eps := by
  have hh := Rat.mul_le_mul_of_nonneg_left hinner hp
  grind

theorem doubleLogarithmicCost (a : Rat) :
    2*a+(2*a+2)*a = 2*a*a+4*a := by grind

/-- Rational conservative certificate for the explicit cosine rectangle:
central contrast 2 minus both geometric tails using pi < 22/7 and rho < 1/5. -/
theorem positiveCosineWitness :
    (0:Rat)<2-2*(22/7)*(1/5)/(1-1/5) := by grind

/-- Finite discrepancy budgets for a tower, without dividing by the target arc size. -/
theorem addArcBudgets (a b e d : Rat) (ha : a ≤ e) (hb : b ≤ d) :
    a+b ≤ e+d := by grind

end Bgs.W6PolynomialRadialResolutionFinite
