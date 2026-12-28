import Std
namespace Bgs.NativeFarClockScaleGuard

theorem any_distinct_shift_forces_positive_lag (q d v w : Int)
    (hq : 2*d+1 ≤ q) (hv : -d ≤ v) (hw : w ≤ d) :
    0 < q+v-w := by omega

theorem geometric_power_margin : (241 : Rat)/320 < 1 ∧ (12 : Rat)/32 < 3/4 := by
  decide +kernel

theorem scalar_tower_normalization (t a c : Rat) (h : t*a=1/2) :
    1-t*c+t*(c-a)=1/2 := by grind

theorem polarization (aa bb ab ba : Rat) :
    (aa+bb+ab+ba)-(aa+bb-ab-ba)=2*(ab+ba) := by grind

theorem shrinking_carrier_exponents :
    (-13 : Rat)/4+8/4 < -1+2/4 ∧
    (-2 : Rat)+4/4 < -2/4 ∧
    4*((-1 : Rat)/8)+2/8 = -1/4 ∧
    3*((1 : Rat)/4)-1 = -1/4 := by decide +kernel

end Bgs.NativeFarClockScaleGuard

#print axioms Bgs.NativeFarClockScaleGuard.geometric_power_margin
#print axioms Bgs.NativeFarClockScaleGuard.shrinking_carrier_exponents
