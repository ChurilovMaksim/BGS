import Std

namespace Bgs.NativeSplitOrbitEchoGuard
theorem split_step_mod_seven :
    ((3 + 2 * 10 : Nat)^3 % 49) = 15 := by native_decide
theorem opposite_tame_roots :
    ((7 - 1 : Nat)^2 % 7) = 1 ∧ (∀ x : Fin 7, (x.val^2 % 7) ≠ 6) := by native_decide
theorem mean_value_gain_margin :
    (1 : Rat)/250 - 1/1000 = 3/1000 := by native_decide
end Bgs.NativeSplitOrbitEchoGuard
