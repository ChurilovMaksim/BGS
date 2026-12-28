import Std
namespace Bgs.NativeSevenTwirlCurvatureGuard
theorem curvature_arithmetic :
    (9 : Rat)/49 *(79596181/12000000) = 238788543/196000000 := by decide +kernel
theorem dominant_class_arithmetic :
    (2 : Rat)*(7/3)*7*(9/20)^2 = 1323/200 ∧
      (79596181 : Rat)/12000000 - 1323/200 = 216181/12000000 := by decide +kernel
end Bgs.NativeSevenTwirlCurvatureGuard
namespace Bgs.NativeSevenPrimitiveTwirlGuard
theorem dominant_budget :
    ((2 : Rat)*9/20)^2*(7^3/3^2) = 3087/100 ∧
      (18 : Rat)/49*(3087/100)/2 = 567/100 ∧
      (1323 : Rat)/200-567/100 = 189/200 := by decide +kernel
theorem decomposition_weights :
    (18 : Rat)/49+30/49+1/49=1 ∧
      (36 : Rat)/49/2+6/49+6/49=30/49 := by decide +kernel
end Bgs.NativeSevenPrimitiveTwirlGuard

namespace Bgs.NativeSevenPrimitiveTwirlGuard
theorem linearized_dephasing :
    (4 : Rat)*(216181/12000000)/(3087/100) < (51/1000)^2 ∧
      (1 : Rat)-27/98+51/1000<39/50 := by decide +kernel
end Bgs.NativeSevenPrimitiveTwirlGuard
namespace Bgs.NativeSevenFullTwirlKernelGuard
def admissible : List Nat := [25,32,39,46]
def squaredLabels : List Nat := [1,64,36]
theorem discriminants_not_zero_mod_49 :
    admissible.all (fun c => squaredLabels.all fun q2 => (2*q2+80*c)%49 != 0) = true := by decide +kernel
theorem finite_fejer_threshold :
    (29*(24 : Rat)/343-1)/28=353/9604 ∧
      (353 : Rat)/9604>1/28 := by decide +kernel
end Bgs.NativeSevenFullTwirlKernelGuard
namespace Bgs.NativeSevenProtectedSecondOrderGuard
theorem finite_curvature_margin :
    (2401 : Rat)^2*1029/2*(270416/10^6) > 10^8+1 ∧
    (2401 : Rat)^2*1029/2*(270417/10^6) < 10^9-1 := by decide +kernel
theorem finite_taylor_norm_ceiling :
    (2 : Nat)*2401*1029 < 5*10^6 := by decide +kernel
end Bgs.NativeSevenProtectedSecondOrderGuard

#print axioms Bgs.NativeSevenTwirlCurvatureGuard.curvature_arithmetic
#print axioms Bgs.NativeSevenTwirlCurvatureGuard.dominant_class_arithmetic
#print axioms Bgs.NativeSevenPrimitiveTwirlGuard.dominant_budget
#print axioms Bgs.NativeSevenPrimitiveTwirlGuard.decomposition_weights
#print axioms Bgs.NativeSevenPrimitiveTwirlGuard.linearized_dephasing
#print axioms Bgs.NativeSevenFullTwirlKernelGuard.discriminants_not_zero_mod_49
#print axioms Bgs.NativeSevenFullTwirlKernelGuard.finite_fejer_threshold
#print axioms Bgs.NativeSevenProtectedSecondOrderGuard.finite_curvature_margin
#print axioms Bgs.NativeSevenProtectedSecondOrderGuard.finite_taylor_norm_ceiling
