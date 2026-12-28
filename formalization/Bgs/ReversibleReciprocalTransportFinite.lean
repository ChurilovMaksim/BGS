import Lean

/-! Scoped finite rational identities for the positive-edge reversible
transport. Geometric Shannon bounds and full matching counting are
proved analytically in the companion note. -/
namespace Bgs.ReversibleReciprocalTransportFinite

/-- The diagonal remainder is nonnegative under edge-product bounds. -/
theorem marginalRemainder (a l r wl wr : Rat)
    (ha : a=l+r)
    (hl : wl ≤ l*a) (hr : wr ≤ r*a) :
    wl+wr ≤ a*a := by
  have he : l*a+r*a=a*a := by grind
  grind

/-- Positive mutual-choice matching term is bounded by the endpoint
square budget, independent of the sizes of the edge amplitudes. -/
theorem mutualChoiceSquareBudget (u v : Rat) (h : 0 ≤ (u-v)*(u-v)) :
    2*u*v ≤ u*u+v*v := by grind

/-- Coefficient identity for choices made by the two endpoints. -/
theorem matchingCoefficient (n : Int) :
    2-3*(2-n)=3*n-4 := by omega

/-- The aggregate matching budget implies sharp two-thirds jump mass. -/
theorem twoThirdsJump (S T M : Rat)
    (hNorm : 2*(S+T)=1)
    (hMatch : 2*T-3*M ≤ S) :
    (2:Rat)/3 ≤ 2*(S+M) := by grind

/-- The dominant-vertex upper bound matches the triple sharp example. -/
theorem sharpTripleJump :
    2*(1-(2:Rat)/3)=(2:Rat)/3 := by native_decide

end Bgs.ReversibleReciprocalTransportFinite
