import Std

/-! Exact denominator-cleared fourth projected-Haar moment and finite auxiliary
phase/union kernels used by the independent native closed-pulse covariance
companion. No analytic sample covariance or compact-group theorem is axiomatized. -/
namespace Bgs.NativeClosedPulseKrylovCovarianceFinite

def denom (n : Int) := (n+1)*(n+2)*(n+3)
def centerNumer (n q : Int) :=
  n^3*q*(q+1)*(q+2)*(q+3) -
    4*q*n^2*q*(q+1)*(q+2)*(n+3) +
    6*q^2*n*q*(q+1)*(n+2)*(n+3) -
    3*q^4*denom n

theorem centralFactor (n q : Int) :
    centerNumer n q=3*q*(n-q)*(2*(n-2*q)^2+q*(n-q)*(n+2)) := by
  simp only [centerNumer,denom]; grind

/-- An explicit nonnegative polynomial certificate, after q=x+1 and n=q+y.
For x,y≥0 this gives the upper bound 15 q² on the true centered moment. -/
theorem fourthUpperCertificate (x y : Int) :
    15*(x+1)^2*denom (x+1+y)-centerNumer (x+1+y) (x+1) =
    15*x^5+165*x^4+675*x^3+1275*x^2+1110*x+360 +
    y^3*(12*x^2+18*x+6) +
    y^2*(42*x^3+222*x^2+318*x+138) +
    y*(45*x^4+354*x^3+957*x^2+1032*x+384) := by
  rw [centralFactor]
  simp only [denom]; grind

theorem realPair (a b s t : Int) :
    (a*s-b*t)^2+(b*s+a*t)^2=(a^2+b^2)*(s^2+t^2) := by grind

theorem unionNumerator (j q ratio : Nat) :
    2*(j*(ratio*q))+j*q=(2*ratio+1)*j*q := by grind

end Bgs.NativeClosedPulseKrylovCovarianceFinite
#print axioms Bgs.NativeClosedPulseKrylovCovarianceFinite.centralFactor
#print axioms Bgs.NativeClosedPulseKrylovCovarianceFinite.fourthUpperCertificate
