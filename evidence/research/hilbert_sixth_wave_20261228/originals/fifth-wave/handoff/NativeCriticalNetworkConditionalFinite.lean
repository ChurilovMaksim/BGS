import Std

/-! Finite constituent arithmetic only. Not a formalization of native W6,
bounded-denominator affinity, character extension theory or complete theorem. -/
namespace Bgs.NativeCriticalNetworkConditionalFinite

/-- The critical clock count with one fewer free representative gains one N. -/
theorem criticalExponent (r s k : Nat) (hr : 1 ≤ r)
    (hs : s = 4*r) (hk : k = 2*r) : (k-1) + (s-2*r) = s-1 := by omega

/-- With all two-period component scores bounded, the clock count is smaller. -/
theorem criticalSmallGcdExponent (r s k : Nat) (hs : s = 4*r)
    (hk : k = 2*r) : s-k = 2*r := by omega

/-- Two positive periods with opposite signed carrier cancellation are equal. -/
theorem balancedPair (m n : Int) (hm : 0 < m) (hn : 0 < n)
    (a b : Int) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1)
    (h : a*m+b*n = 0) : m=n ∧ a=-b := by
  rcases ha with ha|ha <;> rcases hb with hb|hb <;> simp_all <;> omega

/-- Equal-size extension fibres yield exact cancellation of their cardinal in a numerator. -/
theorem extensionFibreNormalization (n c s : Nat) : (n*c)*s = n*(c*s) := by
  rw [Nat.mul_assoc]

/-- An iterated positive conditional product bound propagates through a remaining factor. -/
theorem conditionalRemove (a b c d : Nat) (ha : a ≤ c*b) (hb : b ≤ d) : a ≤ c*d :=
  Nat.le_trans ha (Nat.mul_le_mul_left c hb)

/-- In a component count, equality of total and twice the number of components
precludes any marked component of size above two if all others have size >=2. -/
theorem allCriticalPairs (s k h rest : Nat) (hk : 1≤k) (hs : s=2*k)
    (hh : 2≤h) (hsplit : s=h+rest) (hrest : 2*(k-1)≤rest) : h=2 := by omega

end Bgs.NativeCriticalNetworkConditionalFinite
#print axioms Bgs.NativeCriticalNetworkConditionalFinite.criticalExponent
#print axioms Bgs.NativeCriticalNetworkConditionalFinite.criticalSmallGcdExponent
#print axioms Bgs.NativeCriticalNetworkConditionalFinite.balancedPair
#print axioms Bgs.NativeCriticalNetworkConditionalFinite.extensionFibreNormalization
#print axioms Bgs.NativeCriticalNetworkConditionalFinite.conditionalRemove
#print axioms Bgs.NativeCriticalNetworkConditionalFinite.allCriticalPairs
