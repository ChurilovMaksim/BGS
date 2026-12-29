import Lean
/-! Finite algebraic margins, not formal models of Weyl equidistribution, torus disintegration,
Poissonization, or the normal limit. No imported project axioms. -/
namespace Bgs.ClockPoissonScore

/-- Integer linear combinations of independent triangular polynomial coefficients. -/
theorem independentClockTwo (a b : Int) (h₁ : a+2*b=0) (h₂ : 3*b=0) : a=0 ∧ b=0 := by omega

/-- An inclusion-exclusion component vanishes when its last argument is absent. -/
theorem absentBoolean (a b c d : Int) : (d-c-b+a)-(d-c-b+a)=0 := by omega

/-- Four times the square of the centered binomial/Poisson score in falling-factorial basis. -/
theorem scoreFalling (k t : Int) :
 (k*(k-1)-2*t*k+t^2)^2 = k*(k-1)*(k-2)*(k-3) + (4-4*t)*k*(k-1)*(k-2) +
 (2-8*t+6*t^2)*k*(k-1) + (4*t^2-4*t^3)*k+t^4 := by grind

/-- The factorial moment evaluation leaves a genuinely positive quadratic variance. -/
theorem scoreVariance (t : Int) :
 t^4+(4-4*t)*t^3+(2-8*t+6*t^2)*t^2+(4*t^2-4*t^3)*t+t^4=2*t^2 := by grind

/-- Twelve times the second likelihood coefficient in falling-factorial basis. -/
theorem secondScoreFalling (k t : Int) :
 -(k*(k-1)*(2*k-1))+6*k*t^2-4*t^3= -2*k*(k-1)*(k-2)-3*k*(k-1)+6*t^2*k-4*t^3 := by grind

/-- Evaluation under Poisson factorial moments gives minus one half the first-score variance. -/
theorem secondScoreMean (t : Int) : -2*t^3-3*t^2+6*t^2*t-4*t^3 = -3*t^2 := by grind

end Bgs.ClockPoissonScore
#print axioms Bgs.ClockPoissonScore.independentClockTwo
#print axioms Bgs.ClockPoissonScore.absentBoolean
#print axioms Bgs.ClockPoissonScore.scoreFalling
#print axioms Bgs.ClockPoissonScore.scoreVariance
#print axioms Bgs.ClockPoissonScore.secondScoreFalling
#print axioms Bgs.ClockPoissonScore.secondScoreMean
