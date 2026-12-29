import Lean

/-! Finite algebra of the radial Taylor, Gaussian pair, and origin-overlap checks.
    No formalization of the probability limit or physical BGS. -/
namespace Bgs.NativeBoundedBesselWeakFinite

theorem angularCoefficients :
  (3/8:Rat)*16/24=1/4 ∧ (5/16:Rat)*64/720=1/36 := by grind

theorem radialGaussianTaylor (v : Rat) :
  36*(1-v+2*v^2/4-6*v^3/36)=36-36*v+18*v^2-6*v^3 := by grind

theorem fourthWickConnected (a b c : Rat) :
  (4*a^2*b^2+16*a*b*c^2+4*c^4)-(2*a^2)*(2*b^2)=16*a*b*c^2+4*c^4 := by grind

theorem firstWickConnected (a b c : Rat) : (a*b+c^2)-a*b=c^2 := by grind

theorem rotatedNonnegativeFilter (a b c d : Rat) (h : c^2+d^2=1) :
  (a*c-b*d)^2+(a*d+b*c)^2=a^2+b^2 := by
  have t : (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
  rw [t,h]; grind

theorem squarePeriodizationCross (a b c d : Rat) :
  (a+c)^2+(b+d)^2-(a^2+b^2)-(c^2+d^2)=2*(a*c+b*d) := by grind

theorem countedBadOrigins (n bad cutoff varianceBudget : Nat)
  (h : bad*cutoff ≤ varianceBudget) (h2 : n≤bad) : n*cutoff≤varianceBudget := by
  exact Nat.le_trans (Nat.mul_le_mul_right cutoff h2) h

end Bgs.NativeBoundedBesselWeakFinite
