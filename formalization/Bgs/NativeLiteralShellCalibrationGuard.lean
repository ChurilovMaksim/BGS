import Std
namespace Bgs.NativeLiteralShellCalibrationGuard

private def amin : Rat := 4/7-95/(2*1000000)

theorem power_finite_lower :
    (21 : Rat)/50*amin^2>137/1000 ∧ (108 : Rat)*amin^2>1 := by
  decide +kernel

theorem finite_shell_populations :
    amin>(254 : Rat)/1000+(1-(254 : Rat)/1000)*(17/40) ∧
    amin>(556 : Rat)/1000+(1-(556 : Rat)/1000)*(17/40)^4 ∧
    amin>(57138 : Rat)/100000+(1-(57138 : Rat)/100000)*(17/40)^32 := by
  decide +kernel

end Bgs.NativeLiteralShellCalibrationGuard

#print axioms Bgs.NativeLiteralShellCalibrationGuard.power_finite_lower
#print axioms Bgs.NativeLiteralShellCalibrationGuard.finite_shell_populations
