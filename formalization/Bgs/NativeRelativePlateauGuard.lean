import Std
namespace Bgs.NativeRelativePlateauGuard

theorem relative_finite_lower :
    (2 : Rat)/7 + (186-152)/2401 - 1/36 - 1/686 = 23393/86436 := by native_decide

theorem finite_sign_threshold :
    let r : Rat := 1/8000
    let epsilon := 24*r+47*r^2
    (7 : Rat)^90 / 10^80 < r ∧
      23393/86436 - epsilon*(4+epsilon) > 129/500 ∧
      (129 : Rat)/500 > 1/4+2/343 := by native_decide

theorem absolute_baseline :
    (1 : Rat)/4 - 1/48 = 11/48 := by native_decide

end Bgs.NativeRelativePlateauGuard

namespace Bgs.NativeRelativePlateauGuard
theorem finite_edge_excess :
    (129 : Rat)/500-1/4+1/6-2/(3*343^2)-1/(2*343^3)-9/64 > 1/30 := by native_decide
theorem explicit_clip_tail :
    (804 : Nat) <= 3*343 ∧
      (16 : Rat)/(9*400)+32/(9*343^2)<1/192 := by native_decide
end Bgs.NativeRelativePlateauGuard

namespace Bgs.NativeRelativePlateauGuard
theorem center_threshold :
    (100 : Rat)/2401 + 101/7056 + 1/(4*343) + 1/343^2 <
      (6/25)^2 ∧ ((6 : Rat)/25+7/100)^2 < 1/10 ∧
      (1 : Rat)/10 < 1/8-2/343^2 := by native_decide
theorem side_threshold :
    (99 : Rat)^2/100^2 > 49/50 ∧ (2 : Rat)/35+1/343<1/10 := by native_decide
theorem chronological_threshold :
    let r : Rat := 57/10000
    (7 : Rat)^92/10^80 < r ∧ 12*r+(70/3)*r^2 < 7/100 := by native_decide
end Bgs.NativeRelativePlateauGuard

-- Explicit native-decision trust disclosure; no theorem or proof changed.
#print axioms Bgs.NativeRelativePlateauGuard.relative_finite_lower
#print axioms Bgs.NativeRelativePlateauGuard.finite_sign_threshold
#print axioms Bgs.NativeRelativePlateauGuard.absolute_baseline
#print axioms Bgs.NativeRelativePlateauGuard.finite_edge_excess
#print axioms Bgs.NativeRelativePlateauGuard.explicit_clip_tail
#print axioms Bgs.NativeRelativePlateauGuard.center_threshold
#print axioms Bgs.NativeRelativePlateauGuard.side_threshold
#print axioms Bgs.NativeRelativePlateauGuard.chronological_threshold
