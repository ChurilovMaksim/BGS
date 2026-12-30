import Lean

/-! Finite rational algebra only. The analytic first-return, covariance and
native weighted limits are established separately. -/
namespace Bgs.NativeTwoPortANOVAFinite

theorem pairExpand (A B x D d e J : Rat)
    (hd : d=1-A) (he : e=1-B)
    (hJ : J*d*e = (1-(A*B-2*x+D))*d*e-(d*d*B+2*d*x+A*D)*e-(e*e*A+2*e*x+B*D)*d) :
    J*d*e = (d*e-2*x)*d*e-(d*e+A*e+B*d)*D := by grind

theorem diagonalDeficit (t h u g k : Rat)
    (hh : h=1-t*t) (hk : t*t*k=h*h*u-2*h*g+1) :
    t*t*(1-k)=h*(2*g-1-h*u) := by grind

theorem resetNorm (xj yj μ nx ny w2 : Rat)
    (h1 : nx=1+xj) (h2 : ny=μ+yj) (h3 : xj=w2*yj) :
    1-μ=nx-ny+(1-w2)*yj := by grind

theorem productBound (a b : Rat) (h : 0≤(a-b)^2) :
    2*a*b≤a*a+b*b := by grind

theorem weightedRow (a b c d : Rat) (ha : a≤c) (hb : b≤d) :
    a+b≤c+d := by grind

theorem quarticBound (x y d k : Rat) (hx : x≤k*d) (hy : 0≤y) :
    x*y≤k*d*y := Rat.mul_le_mul_of_nonneg_right hx hy

theorem diagonalUpper (h t2 H g d : Rat)
    (hd : t2*d = h*(H-h*g)) (hh : 0≤h) (hg : 0≤g) :
    t2*d≤h*H := by
  have ht := Rat.mul_nonneg hh hg
  have hs := Rat.mul_nonneg hh ht
  grind

theorem covarianceExpansion (a b c d : Rat) :
    (a+c)*(b+d)-(a*b+c*d)=a*d+c*b := by grind

#print axioms pairExpand
#print axioms diagonalDeficit
#print axioms resetNorm
#print axioms productBound
#print axioms weightedRow
#print axioms quarticBound
#print axioms diagonalUpper
#print axioms covarianceExpansion
end Bgs.NativeTwoPortANOVAFinite
