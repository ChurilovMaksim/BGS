import Lean
/-! Finite rational constituents of the bead height-integrated identity,
    bounded harmonic tail test and positive broad-kernel comparison only.
    No infinite analytic stationarity, stochastic probability, covariance
    measure or Sine-beta uniqueness is formalized here. -/
namespace Bgs.BeadInverseHeightFinite

theorem squareIncrement (v d : Rat) : (v+d)^2-v^2=2*v*d+d^2 := by grind

theorem conjugateCovariance (ar ai br bi : Rat)
    (h : ar*br-ai*bi=0) : ar*br+ai*bi=2*ai*bi := by grind

theorem midpointTransfer (r t : Rat) :
  2*((r+t)/2)-r=t ∧ r+t-(r+t)/2=(r+t)/2 ∧
  (((r+t)/2)+(2*t-(r+t)/2))/2=t := by grind

theorem halfPlaneTailIdentity (x y a : Rat) :
  2*(x^2+y^2+a*x)-((x+a)^2+y^2)=x^2+y^2-a^2 := by grind

theorem halfPlaneTail (x y a : Rat) (h : a^2≤x^2+y^2) :
  (x+a)^2+y^2≤2*(x^2+y^2+a*x) := by
  have he := halfPlaneTailIdentity x y a
  grind

theorem broadDenominatorIdentity (a r u s : Rat) :
  2*a^2*(r^2+(u+s)^2)-(a^2*r^2+u^2) =
  (a^2*r^2-2*s^2)+(u+2*s)^2+2*(a^2-1)*(u+s)^2 := by grind

private theorem sqNonneg (x : Rat) : 0 ≤ x^2 := by
  by_cases hx : 0≤x
  · exact Rat.pow_nonneg hx
  · have hn : 0≤ -x := by grind
    have he : x^2=(-x)^2 := by grind
    rw [he]
    exact Rat.pow_nonneg hn

theorem broadDenominator (a r u s : Rat)
    (ha : 1≤a^2) (hs : 2*s^2≤a^2*r^2) :
    a^2*r^2+u^2≤2*a^2*(r^2+(u+s)^2) := by
  have he := broadDenominatorIdentity a r u s
  have h1 : 0≤a^2*r^2-2*s^2 := by grind
  have h2 := sqNonneg (u+2*s)
  have h3 : 0≤2*(a^2-1) := by grind
  have h4 : 0≤2*(a^2-1)*(u+s)^2 := Rat.mul_nonneg h3 (sqNonneg (u+s))
  grind

#print axioms squareIncrement
#print axioms conjugateCovariance
#print axioms midpointTransfer
#print axioms halfPlaneTailIdentity
#print axioms halfPlaneTail
#print axioms broadDenominatorIdentity
#print axioms broadDenominator
end Bgs.BeadInverseHeightFinite
