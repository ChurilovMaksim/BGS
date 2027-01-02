import Std.Tactic

-- Bounded integer identities used by the circular buffer. No claim to
-- formalize the maximal inequality or the spectral interlacing theorem.
theorem buffer_nonnegative (n a b : Int) (h : b ≤ n + a) : 0 ≤ n + a - b := by omega

theorem interval_balance (n1 n2 d0 d1 d2 : Int) :
    (n1 + d0 - d1) + (n2 + d1 - d2) = n1 + n2 + d0 - d2 := by omega

theorem high_component_balance (n1 n2 r y1 y2 : Int)
    (h : y1 + y2 = n1 + n2 - r) (hy : y1 ≤ y2) :
    2 * y1 ≤ n1 + n2 - r := by omega

theorem sparse_donor_edit (n y k : Int) (h : y ≤ n) :
    n - min (n-y) (max 0 (n-k)) = max y (min n k) := by omega

theorem sparse_donor_bound (n y k : Int) (h : y ≤ n) :
    min (n-y) (max 0 (n-k)) ≤ max 0 (n-k) := by omega

#print axioms buffer_nonnegative
#print axioms interval_balance
#print axioms high_component_balance
#print axioms sparse_donor_edit
#print axioms sparse_donor_bound
