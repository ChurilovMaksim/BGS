import Lean

namespace BGS.NativeDiscriminantBandGuard

theorem weightedCentralJump : (336 : Int) - (-240) = 576 := by decide
theorem totalVariation : (576 : Nat) + 576 = 1152 := by decide
theorem exactCUEThreshold : (3 : Nat) * 1152 = 8 * 432 := by decide
theorem orderedPairDefect (a b c d : Int) (h : a = b) :
    (c - d) - (a - b) = c - d := by omega

end BGS.NativeDiscriminantBandGuard
