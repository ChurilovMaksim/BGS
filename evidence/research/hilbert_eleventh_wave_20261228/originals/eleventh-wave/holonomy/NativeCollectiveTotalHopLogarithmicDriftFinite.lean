import Std
/-! Exact arithmetic guards for scaled logarithmic-drift estimates.
No formalization of the smooth shear, Egorov or full quantum norm proof. -/
namespace Bgs.NativeCollectiveTotalHopLogarithmicDriftFinite
/-- For δ=N^(-2/5), K=N^(3/5), the squared scale residuals all decay. -/
theorem moyalExponent : (3*2-2*5 : Int)= -4 := by decide
theorem gridExponent : (2-5 : Int)= -3 := by decide
theorem awExponent : (4-5 : Int)= -1 := by decide
theorem ambiguityExponent : (5-2*3 : Int)= -1 := by decide
/-- A fixed amplitude 1/1000 leaves the uniform quadratic margin:
s²/16−3s⁴ > s²/32. -/
theorem shearMargin : (1000 : Nat)^2 > 3*32 := by decide
theorem shearCount : (4*2*2 : Nat)=16 := by decide
/-- Lie interpolation derivative error is small even after adapted C¹
coordinate conversion. Clear powers of ten in the conservative budgets. -/
theorem bracketDerivativeBudget : (3 : Nat)*10^6*400<10^12 := by decide
end Bgs.NativeCollectiveTotalHopLogarithmicDriftFinite
