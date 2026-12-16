import Lean

namespace BGS.NativeVarianceBandGuard

theorem derivativeVariation : (208 : Int) - (-176) = 384 := by decide
theorem mergedVariation : (384 : Nat) + 384 = 768 := by decide
theorem orderedHalfBudget : (2 : Nat) * 288 = 576 := by decide
theorem noTangentCost (actual expected : Int) (h : actual = expected) :
    actual - expected = 0 := by omega

end BGS.NativeVarianceBandGuard
