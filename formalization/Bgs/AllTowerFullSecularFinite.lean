import Init
namespace Bgs.NativeAllTowerFullSecular

/-- Strictly more private labels than lower labels cannot all be consumed
if the consumed set is bounded by the lower count. -/
theorem privateRemains (privateCount lowerCount consumed : Nat)
    (h₁ : lowerCount < privateCount)
    (h₂ : consumed ≤ lowerCount) :
    0 < privateCount - consumed := by omega

/-- The factor 1681/3360 in the common-wall count is strictly less
than one; expressed without division. -/
theorem lowerPairsStrict (p l : Nat) (hp : 0 < p)
    (h : 3360 * l ≤ 1681 * p) : l < p := by omega

end Bgs.NativeAllTowerFullSecular
