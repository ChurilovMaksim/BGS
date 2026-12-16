import Lean

namespace BGS.NativeRotationMeetingGuard

theorem translationDefect (edges comps fullCycles : Nat)
    (hc : comps ≤ edges) (ht : 2 * fullCycles ≤ edges - comps) :
    comps + (edges - comps + 1) / 2 ≤ edges - fullCycles := by omega

theorem truncatedExpLower : (32 : Nat) + 5 * 8 + 25 > 3 * 32 := by decide

theorem compactGapNumerator : (5 : Nat) * 15 - 2 * 2 - 2 * 30 = 11 := by decide

theorem abelGapNumerator : (32 : Nat) - 2 * 9 = 14 := by decide

theorem separatedSineBandwidth : (11 : Nat) < 4 * 8 := by decide

end BGS.NativeRotationMeetingGuard
