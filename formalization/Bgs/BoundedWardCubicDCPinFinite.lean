import Lean

/-! Scoped algebraic checks for the one cubic Abel pin and constant density
DC defect. No CUE limit, moment tightness or native signed bound is formalized. -/
namespace Bgs.BoundedWardCubicDCPinFinite

theorem cubicDensityGap (d : Rat) :
 (d-1)*(d-1)*(d+2)=d*d*d-3*d+2 := by grind

theorem centeredCubeMixture (m3 m1 : Rat) (h : m1=1) :
 m3-3*m1+2=m3-1 := by grind

theorem densityDCConstant (m3 m1 invA : Rat) (h : m1=1) :
 (m3-1)/6+(m1-1)*invA=(m3-1)/6 := by grind

theorem cubicOnePinChain (a b c d : Rat) (h1 : a≤b) (h2 : b≤c) (h3 : c≤d) (h4 : d≤a) :
 a=b ∧ b=c ∧ c=d := by grind

theorem pairedCubeLower (x c y : Rat) (hx : 0≤x) (hc : 0≤c) (h : c*x≤y) :
 (c*x)*(c*x)*(c*x)≤y*y*y := by
  have h0 := Rat.mul_nonneg hc hx
  have h1 := Rat.mul_le_mul_of_nonneg_right h h0
  have h2 := Rat.mul_le_mul_of_nonneg_left h (show 0≤y by grind)
  have hsq : (c*x)*(c*x)≤y*y := by grind
  have h3 := Rat.mul_le_mul_of_nonneg_right hsq h0
  have h4 := Rat.mul_le_mul_of_nonneg_left h (show 0≤y*y from Rat.mul_nonneg (by grind) (by grind))
  grind

end Bgs.BoundedWardCubicDCPinFinite
#print axioms Bgs.BoundedWardCubicDCPinFinite.cubicDensityGap
#print axioms Bgs.BoundedWardCubicDCPinFinite.centeredCubeMixture
#print axioms Bgs.BoundedWardCubicDCPinFinite.densityDCConstant
#print axioms Bgs.BoundedWardCubicDCPinFinite.cubicOnePinChain
#print axioms Bgs.BoundedWardCubicDCPinFinite.pairedCubeLower
