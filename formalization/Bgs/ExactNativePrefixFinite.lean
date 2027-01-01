import Lean

/-! Finite algebraic controls for exact trace fitting and the common-origin mode obstruction.
These are not a formalization of the full Dyson semigroup, Banach fixed-point theorem, or the sine DPP. -/
namespace Bgs.ExactNativePrefixFinite

theorem oddModeCount (J : Nat) : 1+J+J=2*J+1 := by omega

theorem centeredJitters (a h : Rat) : (a-h)+(a+h)=2*a := by grind

theorem commonTranslationKeepsSimple (a b d : Rat) (h : a≠b) : a+d ≠ b+d := by grind

theorem liftedTotalFixed (w t q : Rat) (h : w*t+q=0) (old : Rat) : old+w*t+q=old := by grind

theorem phaseNormProduct (a b c d : Rat) :
  (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind

theorem fixedPointBall (E y err : Rat) (hE : 0≤E) (hy : y≤E) (he : err≤(2*E)/3) : y+err≤2*E := by grind

theorem continuousCorrectionIsExact (u target Fu : Rat)
    (h : u=u-Fu+target) : Fu=target := by grind

-- Increment of the exact sum of j(k−j) over j=1,…,k−1, used in the cut-and-join forcing.
theorem splitBudgetInduction (k : Int) : (k+1)^3-(k+1)-(k^3-k)=3*k*(k+1) := by grind

theorem carrierPhaseNorm (c s : Rat) (unit : c^2+s^2=1) (a b : Rat) :
  (a*c-b*s)^2+(a*s+b*c)^2=a^2+b^2 := by grind [phaseNormProduct]

#print axioms oddModeCount
#print axioms centeredJitters
#print axioms commonTranslationKeepsSimple
#print axioms liftedTotalFixed
#print axioms phaseNormProduct
#print axioms fixedPointBall
#print axioms continuousCorrectionIsExact
#print axioms splitBudgetInduction
#print axioms carrierPhaseNorm
end Bgs.ExactNativePrefixFinite
