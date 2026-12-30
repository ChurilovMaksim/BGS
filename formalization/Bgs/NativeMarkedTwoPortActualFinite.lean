import Lean

/-! Finite rational algebra only. The conditional Poisson mean, martingale
maximal inequality, and native large-dimension good/bad estimates are analytic. -/
namespace Bgs.NativeMarkedTwoPortActualFinite

theorem fourthExpansion (y d : Rat) :
  (y+d)^4 = y^4+4*y^3*d+6*y*y*d*d+4*y*d^3+d^4 := by grind

theorem markedTransmissionSign (q T D X C : Rat)
    (hX : T-D = -X/2+C) (hT : q = T-D) :
    -2*q = X-2*C := by grind

theorem cutoffLow (z x Q : Rat) (hz : 0≤z) (hx : x≤Q) :
    z*x≤Q*z := by
  have h := Rat.mul_le_mul_of_nonneg_right hx hz
  grind

theorem cutoffHigh (z x Q : Rat) (hz : z≤x) (hx : 0≤x)
    (hq : 0≤Q) (hqx : Q≤x) (hz0 : 0≤z) : Q*Q*z*x≤x*x*x*x := by
  have h1 := Rat.mul_le_mul_of_nonneg_right hqx hq
  have h2 := Rat.mul_le_mul_of_nonneg_right hqx hx
  have hq2 := Rat.mul_nonneg hq hq
  have hxx := Rat.mul_nonneg hx hx
  have h3 : Q*Q≤x*x := by grind
  have h4 := Rat.mul_le_mul_of_nonneg_right h3 hz0
  have h5 := Rat.mul_le_mul_of_nonneg_right hz hxx
  have h6 : Q*Q*z≤x*x*x := by grind
  have h7 := Rat.mul_le_mul_of_nonneg_right h6 hx
  grind

theorem goodProductLoss (x y u v e : Rat) (hx : 0≤x) (hy : 0≤y)
    (hu : 0≤u) (hv : 0≤v) (hux : u≤x) (hvy : v≤y)
    (heu : x-u≤e*x) (hev : y-v≤e*y) :
    0≤x*y-u*v ∧ x*y-u*v≤2*e*x*y := by
  have h1 := Rat.mul_le_mul_of_nonneg_right hux hv
  have h2 := Rat.mul_le_mul_of_nonneg_right hvy hx
  have h3 := Rat.mul_le_mul_of_nonneg_right heu hy
  have h4 := Rat.mul_le_mul_of_nonneg_right hev hu
  have h5 := Rat.mul_nonneg hx hy
  have h6 : 0≤e*y := by grind
  have h7 := Rat.mul_le_mul_of_nonneg_right hux h6
  grind

theorem ratioLogNormalization (a logDdiff integral : Rat)
    (h : logDdiff = 2*a-integral) : -2*a+logDdiff = -integral := by grind

theorem donorMoment (x D Y : Rat) (hx : 0≤x) (hD : 0≤D) (hY : Y=x*x+D*x) : 0≤Y := by
  have h1 := Rat.mul_nonneg hx hx
  have h2 := Rat.mul_nonneg hD hx
  grind

#print axioms fourthExpansion
#print axioms markedTransmissionSign
#print axioms cutoffLow
#print axioms cutoffHigh
#print axioms goodProductLoss
#print axioms ratioLogNormalization
#print axioms donorMoment
end Bgs.NativeMarkedTwoPortActualFinite
