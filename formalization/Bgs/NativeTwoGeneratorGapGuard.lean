import Std
namespace Bgs.NativeTwoGeneratorGapGuard
theorem detector_norm :
    (156 : Int)^2 - 2*187^2 = -2*151^2 := by native_decide
theorem detector_inverse_twist_first :
    3*(156 : Int)-4*187=95*156-151*100 := by native_decide
theorem detector_inverse_twist_second :
    -2*(156 : Int)+3*187=95*187-151*116 := by native_decide
theorem rational_grid_denominator :
    4*((156 : Int)*(-873)-(-187)*1216)=16*151^2 := by native_decide
theorem phase_separation_nominal :
    4/(151 : Rat) > 2/100 := by native_decide
theorem effective_residual_squares :
    ((1 : Rat)/10^10)^2=1/10^20 := by native_decide
end Bgs.NativeTwoGeneratorGapGuard
