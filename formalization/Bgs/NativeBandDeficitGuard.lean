import Std
namespace Bgs.NativeBandDeficitGuard

theorem bare_bound_at_first_certified_dimension :
    (32 : Rat)/49 + 14496/16807 + 199/441 + 8/343 + 16/343^2 < 2 := by native_decide

theorem clipped_threshold_arithmetic :
    (2 : Rat) < (17/12)^2 ∧ (17 : Rat)/12 + 7/300 < 3/2 ∧
      (8 : Rat)/3 - 9/4 = 5/12 := by native_decide

theorem last_certified_exponent :
    (7 : Nat)^36 ≤ 10^31 ∧ 10^31 < 7^37 := by native_decide

end Bgs.NativeBandDeficitGuard

namespace Bgs.NativeBandDeficitGuard

theorem finite_chronological_cutoff :
    (7 : Rat)^92 / 10^80 < 57/10000 ∧
      (24 : Rat)*(57/10000) + 47*(57/10000)^2 < 1/6 := by native_decide

theorem finite_bare_three_shell_bound :
    (32 : Rat)/49 + 14496/16807 + 30809888/282475249 +
      16*(7/(6*294)+1/115248) + 8/343 + 16/343^2 < 16/9 := by native_decide

end Bgs.NativeBandDeficitGuard

-- Explicit native-decision trust disclosure; no theorem or proof changed.
#print axioms Bgs.NativeBandDeficitGuard.bare_bound_at_first_certified_dimension
#print axioms Bgs.NativeBandDeficitGuard.clipped_threshold_arithmetic
#print axioms Bgs.NativeBandDeficitGuard.last_certified_exponent
#print axioms Bgs.NativeBandDeficitGuard.finite_chronological_cutoff
#print axioms Bgs.NativeBandDeficitGuard.finite_bare_three_shell_bound
