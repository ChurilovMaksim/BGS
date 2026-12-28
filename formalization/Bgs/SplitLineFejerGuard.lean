import Std
namespace Bgs.SplitLineFejerGuard

/-- Finite kernel arithmetic, not the analytic two-window proof. -/
theorem hensel_square : (10 : Nat)^2 % 49 = 2 := by decide
theorem detector_order_seed : ((3+2*10 : Nat)^3) % 49 = 15 := by decide
theorem tame_real_character :
    ([1,2,4,6,5,3] : List Nat).mergeSort = [1,2,3,4,5,6] := by simp [List.mergeSort]
theorem affine_congruence_at_seed :
    (3*10+4 : Nat) % 49 = ((3+2*10)*10) % 49 := by decide
/-- The window areas on the denominator 3 scale: ramp is 12, flat 8. -/
theorem corrected_plateau_target : (8 : Int) - 12 = -4 := by decide

end Bgs.SplitLineFejerGuard

#print axioms Bgs.SplitLineFejerGuard.tame_real_character
