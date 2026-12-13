import Std
namespace Bgs.NativeProtectedLiftDensityGuard
theorem square_fraction_fixed_point :
    (7 : Rat)/16 = 3/7 + (7/16)/49 := by native_decide
theorem protected_fraction :
    1 - (3 : Rat)/7 * (7/16) = 13/16 := by native_decide
theorem protected_rank_fraction :
    (6 : Rat)/49 * (13/16) = 39/392 := by native_decide
theorem first_finite_fraction :
    (6 : Rat)/49 * (1-3/7) = 24/343 := by native_decide
theorem separated_bad_residues :
    ((2*1^2+80*11 : Nat)%49 == 0) &&
    ((2*8^2+80*18 : Nat)%49 == 0) &&
    ((2*6^2+80*4 : Nat)%49 == 0) := by native_decide
end Bgs.NativeProtectedLiftDensityGuard
