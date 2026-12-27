import Std

/-! Denominator-cleared projection-loss ratio and spectral arc budget
for the actual-native marginal escape corollary; Hilbert geometry is separate. -/
namespace Bgs.MarginalEscapeFinite

theorem projectionRatioIdentity (D p : Int) :
    (D-p)^2*(D+p) = (D-p)*(D^2-p^2) := by grind

/-- At p≤1/2, the positive loss ratio (1-p)/(1+p)≥1/3. -/
theorem oneThirdRatio (D p : Nat) (h : 2*p ≤ D) :
    D+p ≤ 3*(D-p) := by omega

/-- Number of dates and their telescoping lags in a square sum. -/
theorem squareLagBound (j m : Nat) (h : j ≤ m) :
    j^2 ≤ m^2 := Nat.pow_le_pow_left h 2

#print axioms projectionRatioIdentity
#print axioms oneThirdRatio
#print axioms squareLagBound
end Bgs.MarginalEscapeFinite
