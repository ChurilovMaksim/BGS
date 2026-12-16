import Lean

namespace BGS.NativeBalancedCycleGuard

theorem twoIndependentSlides (l src target a b : Int)
    (h : target = src + l) :
    target + b = src + a + (l + b - a) := by omega

theorem preservedClockOffset (source target e : Int) :
    (source + e) - (target + e) = source - target := by omega

theorem fullBalancedTriplesHaveRows (q : Nat) (hq : 3 ≤ q) :
    2 ≤ q - 1 := by omega

-- Reciprocal mass preservation equates the zeroth and second moments.
theorem anchorDefect (mass first second defect : Int)
    (moment : second = mass) (expand : defect = second - 2 * first + mass) :
    2 * (mass - first) = defect := by omega

end BGS.NativeBalancedCycleGuard
