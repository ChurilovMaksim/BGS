import Std
/-! Finite constituent arithmetic; not formalization of the native twisted
spectral gap, quantum Egorov, or semiclassical measures. -/
namespace Bgs.NativeUniformAffineCollectiveCalendarFinite

/-- The nonzero positive temporal aliases are far outside the centered
representative interval. The elementary product lower bound is an explicit hypothesis. -/
theorem centeredPositiveAlias (n k c : Int) (hnk : n≤n*k) (hc : -n≤2*c) :
    n*k≤2*(n*k+c) := by omega

/-- Negative aliases obey the corresponding reflected bound. -/
theorem centeredNegativeAlias (n k c : Int) (hnk : n≤n*k) (hc : 2*c≤n) :
    n*k≤ -2*(-(n*k)+c) := by omega

/-- If at least one of three frequency projectors removes the constant line,
at most two of them keep it. -/
theorem constantTwistGap (k : Nat) (h : k<3) : k≤2 := by omega

/-- Squared projection losses telescope for unequal affine projectors too. -/
theorem affineProjectionLoss (n n₁ n₂ l₁ l₂ : Nat) (h₁ : n=n₁+l₁)
    (h₂ : n₁=n₂+l₂) : n=n₂+l₁+l₂ := by omega

/-- Pair the d−1 internal edges after the first affine projection. -/
theorem calendarPairs (d : Nat) : 2*((d-1)/2)≤d-1 ∧ d-1≤2*((d-1)/2)+1 := by omega

/-- The fiber-size exponent is consistent with the number of characters. -/
theorem fiberPowerBudget (n d k : Nat) (h : k≤d) : n^(d-k)*n^k=n^d := by
  rw [← Nat.pow_add]
  have he : d-k+k=d := by omega
  rw [he]
end Bgs.NativeUniformAffineCollectiveCalendarFinite
#print axioms Bgs.NativeUniformAffineCollectiveCalendarFinite.centeredPositiveAlias
#print axioms Bgs.NativeUniformAffineCollectiveCalendarFinite.centeredNegativeAlias
#print axioms Bgs.NativeUniformAffineCollectiveCalendarFinite.constantTwistGap
#print axioms Bgs.NativeUniformAffineCollectiveCalendarFinite.affineProjectionLoss
#print axioms Bgs.NativeUniformAffineCollectiveCalendarFinite.calendarPairs
#print axioms Bgs.NativeUniformAffineCollectiveCalendarFinite.fiberPowerBudget
