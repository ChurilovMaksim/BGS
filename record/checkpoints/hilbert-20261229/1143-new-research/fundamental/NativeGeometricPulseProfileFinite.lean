import Lean

/-! Finite algebra of the localized cycle split, remaining-neighbor control,
    sharp root-grid multiplicities and repeated Brownian covariance form.
    No formalization of subsequential measure or Gaussian path limits. -/
namespace Bgs.NativeGeometricPulseProfileFinite

theorem suppressCycle (weight factor scale : Rat) :
  weight*scale-weight*factor=weight*(scale-factor) := by grind

theorem repeatedToothCount (k m : Nat) (h : 0<k) :
  k+2*m+m*m=(k-1)+(m+1)^2 := by
  have hk : k-1+1=k := by omega
  have h2 : (m+1)^2=m*m+2*m+1 := by grind
  omega

theorem separatedThird (a b : Rat) : (a+b)^3-a^3-b^3=3*a*b*(a+b) := by grind

theorem repeatedCovariance (n m r s q : Rat) :
  (n+r)*(m+s)+q-r*s=n*m+n*s+m*r+q := by grind

theorem hingePrefixLoss (kept dust total : Nat) (h : kept+dust=total) :
  dust≤total ∧ kept≤total := by omega

theorem orderedProfileBound (k d upper : Nat) (h : k*d*d≤upper) :
  k*d^2≤upper := by grind

end Bgs.NativeGeometricPulseProfileFinite
