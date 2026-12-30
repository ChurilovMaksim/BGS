import Lean

/-! Finite degree support for the centered Poisson moment and integer arithmetic
for the displayed illustrative bounds; not the infinite analytic theorem. -/
namespace Bgs.NativeSingleAdjacentCardinalityPairFinite

theorem minDegree (xs : List Nat) (hx : ∀ a ∈ xs, 2 ≤ a) :
    2 * xs.length ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := hx a (by simp)
    have ht : ∀ b ∈ xs, 2 ≤ b := by
      intro b hb
      exact hx b (by simp [hb])
    have hh := ih ht
    simp at hh ⊢
    omega

theorem moment16PowerBound (xs : List Nat)
    (hx : ∀ a ∈ xs, 2 ≤ a) (hs : xs.sum = 16) :
    xs.length ≤ 8 := by
  have h := minDegree xs hx
  omega

theorem adjacentPair (h : Nat) : 2*h + 1 > 2*h := by omega

-- Exact numerator checks after clearing denominators:
theorem recenteredExample : (-1 : Int)*3*4 = (-3)*2*2 := by decide
theorem fixedChannelExample : ((4-1 : Int)*(-1)+1*2)*3*16 =
    (-3)*4*2*2 := by decide

end Bgs.NativeSingleAdjacentCardinalityPairFinite
#print axioms Bgs.NativeSingleAdjacentCardinalityPairFinite.moment16PowerBound
#print axioms Bgs.NativeSingleAdjacentCardinalityPairFinite.recenteredExample
#print axioms Bgs.NativeSingleAdjacentCardinalityPairFinite.fixedChannelExample
