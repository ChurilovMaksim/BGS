import Lean

/-! Bounded/rational and elementary natural-number checks. No analytic continuation,
Chebyshev convergence, beta integral, measure realization or injectivity formalized. -/
namespace Bgs.ScalarRetrospectionFinite

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

theorem factorialProduct (a b : Nat) : fac a * fac b ≤ fac (a+b) := by
  induction b with
  | zero => simp [fac]
  | succ b ih =>
    calc
      fac a * fac (b+1) = (b+1)*(fac a*fac b) := by simp [fac, Nat.mul_left_comm]
      _ ≤ (a+b+1)*fac (a+b) := Nat.mul_le_mul (by omega) ih
      _ = fac (a+(b+1)) := by rfl

theorem betaFactorialDomination (k : Nat) : fac k * fac (k+1) ≤ fac (2*k+1) := by
  have h := factorialProduct k (k+1)
  have he : k+(k+1)=2*k+1 := by omega
  rwa [he] at h

theorem chebyshevGeometricMeanSquared (x a b : Nat) (ha : x≤a) (hb : x≤b) : x*x ≤ a*b := Nat.mul_le_mul ha hb

theorem ellipseRealMargin (m : Rat) : m-5*(m/4)/4=11*m/16 := by grind

theorem ellipseMinorAxis (r : Rat) : r*(2-1/2)/2=3*r/4 := by grind

theorem harmonicScaling (p q : Rat) (h : p+q ≠ 0) :
  (2*p)*(2*q)/(2*p+2*q)=2*(p*q/(p+q)) := by grind

#print axioms factorialProduct
#print axioms betaFactorialDomination
#print axioms chebyshevGeometricMeanSquared
#print axioms ellipseRealMargin
#print axioms ellipseMinorAxis
#print axioms harmonicScaling
end Bgs.ScalarRetrospectionFinite
