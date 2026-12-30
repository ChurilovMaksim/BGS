import Lean
namespace Bgs.NativeFullLanguageUncorrectedSynchronizedPairDeletionFinite
/-! Finite free-interval and defect exponent arithmetic only. -/
theorem threeFreeIntervals (s a b c : Nat) (h : a+b+c=3*s) :
    s≤a ∨ s≤b ∨ s≤c := by omega

theorem twoDefectsLeaveFree (s a b c : Nat) (h : a+b+c+2=3*s+2) :
    s≤a ∨ s≤b ∨ s≤c := by omega

theorem thirdDefectSaving : (3 : Nat)>2 := by decide
end Bgs.NativeFullLanguageUncorrectedSynchronizedPairDeletionFinite
#print axioms Bgs.NativeFullLanguageUncorrectedSynchronizedPairDeletionFinite.twoDefectsLeaveFree
#print axioms Bgs.NativeFullLanguageUncorrectedSynchronizedPairDeletionFinite.thirdDefectSaving
