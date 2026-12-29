import Lean

/-! Finite algebraic monitoring of the strictly interior second moment,
deterministic mass loss, and exact correlated-pole completion of squares.
No analytic tightness or probability convergence is formalized here. -/
namespace Bgs.ReciprocalPoleClassificationFinite

/-- Split the pointwise duplicated-pole normalizer into the tensor factors. -/
theorem duplicateFactor (d : Rat) : (d*d)*(d*d)=d*d*d*d := by grind

/-- The factor 1-|z|^2 is squared in the second-moment denominator. -/
theorem reciprocalBudget (D v : Rat) (h : D*D*v=1) : v*(D*D)=1 := by grind

/-- Interior and disappearing exterior mass add to the fixed annealed mass. -/
theorem lostMass (c interior : Rat) (h : interior+c=1) :
    1-interior=c := by grind

/-- For positive c, a one-sided Chebyshev/Paley split with first moment at
least c forces tail contribution at least c/2 once its bulk is removed. -/
theorem tailMass (E small tail c : Rat) (hs : small≤c/2)
  (hm : c≤E) (h : E=small+tail) : c/2≤tail := by grind

/-- Root charges add under the square completion. -/
theorem multiShiftSquare (x a b : Rat) :
    (x+a+b)^2=x^2+2*x*(a+b)+a^2+2*a*b+b^2 := by grind

end Bgs.ReciprocalPoleClassificationFinite
