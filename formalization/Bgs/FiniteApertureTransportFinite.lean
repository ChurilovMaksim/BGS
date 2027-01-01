import Lean

namespace FiniteApertureTransportFinite

-- Bounded arithmetic supporting the arc-count error accumulation;
-- no spectral or probabilistic formalization is claimed.
theorem triangleCount (a b c r s : Int)
    (h1 : a - b ≤ r) (h2 : b - c ≤ s) : a - c ≤ r + s := by omega
theorem intervalTwoBound (a b r : Int)
    (h1 : a ≤ b + r) (h2 : b ≤ a + r) : -r ≤ a - b ∧ a - b ≤ r := by omega
theorem rankBudget (r N : Nat) (h : r ≤ N) : 2*r ≤ 2*N := by omega
theorem countChangeBound (p q : Nat) : p + q ≤ 2*(p+q) := by omega
theorem multiplicityRemainder (a b r : Nat) (h : a ≤ b+r) : a-r ≤ b := by omega
#print axioms triangleCount
#print axioms intervalTwoBound
#print axioms rankBudget
#print axioms countChangeBound
#print axioms multiplicityRemainder

end FiniteApertureTransportFinite
