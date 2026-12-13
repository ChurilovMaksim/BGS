import Std
namespace Bgs.NativeSevenCotangentSignsGuard

theorem protected_scaling_residues :
    ([25,32,39,46] : List Nat).map (fun c => (2*c)%49) =
      [1,15,29,43] := by native_decide

theorem interval_budget :
    ((-35 : Rat)+604-39-181)/4000 = 349/4000 ∧
    ((-34 : Rat)+605-37-178)/4000 = 356/4000 := by native_decide

theorem signed_average_enclosure :
    (87 : Rat)/1000 < 349/4000 ∧ (356 : Rat)/4000 < 90/1000 := by native_decide

theorem depth_geometric_normalization :
    ((2 : Rat)*7/6)/49 = 1/21 := by native_decide
end Bgs.NativeSevenCotangentSignsGuard

namespace Bgs.NativeSevenCotangentSignsGuard
theorem protected_variance_lower :
    (2*(63 : Rat)^2+77^2)/(16*100^2) > 85/1000 ∧
      (85 : Rat)/1000*(9/49)/4>1/260 := by native_decide
end Bgs.NativeSevenCotangentSignsGuard

namespace Bgs.NativeSevenCotangentSignsGuard
theorem projected_dephasing_slack :
    ((3 : Rat)/14)^2*(2*(63 : Rat)^2+77^2)/(16*100^2) > 1/260 ∧
      (1 : Rat)/260 > 1/300 := by native_decide
end Bgs.NativeSevenCotangentSignsGuard

namespace Bgs.NativeSevenCotangentSignsGuard
theorem protected_trace_linear_margin :
    (6 : Rat)/343*(3/5) > 1/100 := by native_decide
theorem return_normalized_square_factor :
    ((2 : Rat)*7/3)^2 = 196/9 := by native_decide
end Bgs.NativeSevenCotangentSignsGuard
