import Lean
namespace Bgs.NativeFullLanguageCorrectedBranchSynchronizedPairTransferFinite
/-! Finite exponent and tensor degree arithmetic only. -/
theorem tensorTraceMargin : (4 : Nat)*10+1<1000 := by decide
theorem positiveDegreeHasPositiveFactor (a b : Nat) (h : 0<a+b) : 0<a ∨ 0<b := by omega
end Bgs.NativeFullLanguageCorrectedBranchSynchronizedPairTransferFinite
#print axioms Bgs.NativeFullLanguageCorrectedBranchSynchronizedPairTransferFinite.tensorTraceMargin
#print axioms Bgs.NativeFullLanguageCorrectedBranchSynchronizedPairTransferFinite.positiveDegreeHasPositiveFactor
