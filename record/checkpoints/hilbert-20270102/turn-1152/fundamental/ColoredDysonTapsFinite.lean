import Lean

/-! Finite algebraic kernels for correlated matrix taps; no assertion here is a formalized SDE limit. -/
namespace Bgs.ColoredDysonTapsFinite

theorem twoTapTemperature (p : Rat) :
  2*(p^2+(1-p)^2)=1+(2*p-1)^2 := by grind

theorem exactBetaRange (a b p : Rat) (h:a^2=b-1) (h1:2*p=1+a) :
  2*(p^2+(1-p)^2)=b := by grind

theorem twoTapMinimum (p : Rat) : 1≤2*(p^2+(1-p)^2) := by
  have h : 0≤(2*p-1)^2 := Lean.Grind.OrderedRing.sq_nonneg
  rw [twoTapTemperature]; grind

theorem threeCorrelatedUnitary (a b c : Rat) (h1:3*a=2) (h2:3*b=2) (h3:3*c= -1) :
  a+b+c=1 ∧ a^2+b^2+c^2=1 := by grind

theorem independentNoiseCounter (p q : Rat) : (p+q)^2 - (p^2+q^2) = 2*p*q := by grind

theorem falseSharedLagAlias (a b c : Rat) (h1:3*a=2) (h2:3*b=2) (h3:3*c= -1) :
  9*((a+c)^2+b^2)=5 := by grind

theorem trigonometricTripleCleared (a b c : Rat) (h:c*(a+b)=1-a*b) :
  a*b+b*c+c*a=1 := by grind

theorem vandermondeBookkeeping (n beta S V : Rat) (h:3*V=3*S+n*(n^2-1)) :
  3*(beta*S-V)=3*(beta-1)*S-n*(n^2-1) := by grind

theorem projectionCovariance (g m a b : Rat) :
  g*(a-m)*(b-m) = g*a*b-g*m*(a+b)+g*m^2 := by grind

theorem extremaSlopeAverage (n a s d c : Rat)
    (h:s≤ -(n*a-d)/2) (j:4*c=s) : 8*c≤d-n*a := by grind

theorem meanPolynomialEigenMode (n j : Rat) :
  j*(j-1)-(n-1)*j = -(j*(n-j)) := by grind

theorem commonPhaseBudget (x y a b e : Rat) (h1:-e≤x-y) (h2:x-y≤e)
    (left:a+e<y) (right:y<b-e) : a<x ∧ x<b := by grind

#print axioms twoTapTemperature
#print axioms exactBetaRange
#print axioms twoTapMinimum
#print axioms threeCorrelatedUnitary
#print axioms independentNoiseCounter
#print axioms falseSharedLagAlias
#print axioms trigonometricTripleCleared
#print axioms vandermondeBookkeeping
#print axioms projectionCovariance
#print axioms extremaSlopeAverage
#print axioms meanPolynomialEigenMode
#print axioms commonPhaseBudget
end Bgs.ColoredDysonTapsFinite
