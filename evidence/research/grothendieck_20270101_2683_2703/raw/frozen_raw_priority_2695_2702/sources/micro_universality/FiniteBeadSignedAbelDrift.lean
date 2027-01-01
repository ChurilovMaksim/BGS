import Lean
/-! Rational finite signed-energy constituents only. No analytic midpoint
    transfer, finite/native stationarity or logarithmic energy bound is
    formalized in this file. -/
namespace Bgs.FiniteBeadSignedAbelDrift

theorem signedDrift (v d eps : Rat) (h : (v+d)^2-v^2=eps) :
  2*v*d = eps-d^2 := by grind

theorem positivePartUpper (a b : Rat) : a-b ≤ max (a-b) 0 := by
  by_cases h : a-b≤0
  · grind
  · grind

theorem complexClockDrift (xr xi yr yi : Rat) :
  (yr-xr)^2+(yi-xi)^2+(xr^2+xi^2)-(yr^2+yi^2)
    =2*(xr^2+xi^2)-2*(xr*yr+xi*yi) := by grind

theorem scalarCenter (e c a : Rat) : (e-1)*(c-a)=(e-1)*c-a*(e-1) := by grind

#print axioms signedDrift
#print axioms positivePartUpper
#print axioms complexClockDrift
#print axioms scalarCenter
end Bgs.FiniteBeadSignedAbelDrift
