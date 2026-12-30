import Lean
/-! Finite algebra constituents only; the coefficient enumeration, native flatness,
analytic extension and dimension asymptotic are established in the text. -/
namespace Bgs.NativeEdgeGraphPolymerFinite

theorem factorialRatioCleared (c oldCnt newCnt m n : Rat)
    (hc : oldCnt*m=newCnt*n) (h : c=oldCnt*m) : c=newCnt*n := by grind

theorem twoVertexDet (a b c d t : Rat) :
  (1-t*a)*(1-t*d)-t*t*b*c=1-t*(a+d)+t*t*(a*d-b*c) := by grind

theorem stochasticTwoVertexFactor (a b c d t : Rat)
    (h1 : a+b=1) (h2 : c+d=1) :
    (1-t*a)*(1-t*d)-t*t*b*c=(1-t)*(1-t*(a+d-1)) := by grind

theorem singletonFactor (t : Rat) : (1-t*1)=1-t := by grind

theorem scalarSqrtBound (a c : Rat) (h : 0≤(c-a)*(1-a*c)) :
    a*(1+c)^2≤c*(1+a)^2 := by grind

theorem ratioDiskCross (a c x q : Rat)
    (h1 : 0≤(c-a)*(1-a*c)*(1+x))
    (h2 : 0≤(c-a)*(a+c+2*a*c)*(1-q)) :
    (1-2*c*x+c*c*q)*(1+a)^2≤(1-2*a*x+a*a*q)*(1+c)^2 := by grind

theorem inclusionExclusionTwo (a b both : Rat) :
    (a+b-both)+both=a+b := by grind

theorem compressionProduct (x y bx bY : Rat) (_hx : 0≤x) (hy : 0≤y)
    (hb : 0≤bx) (h1 : x≤bx) (h2 : y≤bY) : x*y≤bx*bY := by
  have t1 := Rat.mul_le_mul_of_nonneg_right h1 hy
  have t2 := Rat.mul_le_mul_of_nonneg_right h2 hb
  grind

#print axioms factorialRatioCleared
#print axioms twoVertexDet
#print axioms stochasticTwoVertexFactor
#print axioms singletonFactor
#print axioms scalarSqrtBound
#print axioms ratioDiskCross
#print axioms inclusionExclusionTwo
#print axioms compressionProduct
end Bgs.NativeEdgeGraphPolymerFinite
