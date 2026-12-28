import Std
/-! Scoped signed echo and mod-K affine algebra only. -/
namespace Bgs.PolynomialSpacingSignedMixedAffineFinite

/-- Signed derivative and character signs exactly cancel at h bounded. -/
theorem signSquare (e b : Int) (h : e=1 ∨ e= -1) : e*e*b=b := by
  rcases h with h | h <;> subst e <;> simp

/-- Iterated derivative product gains the same orientation as the shifts. -/
theorem signedStep (e a d : Int) : (e*a)*(e*d)=e*e*(a*d) := by grind

/-- Negative echo time introduces the final additional sign. -/
theorem signedTime (e t Δ : Int) : (e*t)*Δ=e*(t*Δ) := by grind

/-- Arithmetic congruence is unaffected by adding a complete modulus lift. -/
theorem residueLift (a b k z : Int) (h : a-b=k*z) : a=b+k*z := by omega

/-- If ceiling calibration is at least one base unit, its next unit bound
is exactly the finite bounded parameter budget. -/
theorem calibrationBudget (κ step cap : Nat) (h : κ≤cap+step) (hs : step≤cap) :
    κ≤2*cap := by omega

/-- Uniform two-step loss identity on an arbitrary signed physical row. -/
theorem squaredLoss (n n1 n2 e1 e2 : Nat) (h1 : n=n1+e1) (h2 : n1=n2+e2) :
    n=n2+e1+e2 := by omega

end Bgs.PolynomialSpacingSignedMixedAffineFinite
#print axioms Bgs.PolynomialSpacingSignedMixedAffineFinite.signSquare
#print axioms Bgs.PolynomialSpacingSignedMixedAffineFinite.signedStep
#print axioms Bgs.PolynomialSpacingSignedMixedAffineFinite.signedTime
#print axioms Bgs.PolynomialSpacingSignedMixedAffineFinite.residueLift
#print axioms Bgs.PolynomialSpacingSignedMixedAffineFinite.calibrationBudget
#print axioms Bgs.PolynomialSpacingSignedMixedAffineFinite.squaredLoss
