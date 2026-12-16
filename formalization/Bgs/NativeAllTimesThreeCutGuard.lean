import Lean

namespace BGS.NativeAllTimesThreeCutGuard

theorem shortOffsetsCannotBeLongGap (h L gap : Nat) (hs : h < L) (hg : L ≤ gap) :
    h ≠ gap := by omega

theorem oneShortPhasePower : (1000 : Nat) + 40 + 185 = 1225 := by decide

theorem oneShortDensityPower : (40 : Nat) + 205 = 245 := by decide

theorem twoShortAbsolutePower : (2 * 8 + 1 : Nat) * 49 = 800 + 33 := by decide

end BGS.NativeAllTimesThreeCutGuard
