import Lean

/-! Exact finite support arithmetic for the degree/cardinality truncation.
The infinite orbit-product convergence, Chebyshev estimate, complex Cauchy
bound, and moment-law minimax theorem remain analytic. -/
namespace Bgs.NativeSquareRootVoidJetFinite

def markDegree (xs : List (Nat × Nat)) : Nat := (xs.map Prod.fst).sum
def cardinality (xs : List (Nat × Nat)) : Nat := (xs.map Prod.snd).sum

theorem supportBound (xs : List (Nat × Nat))
    (h : ∀ p ∈ xs, p.2 ≤ p.1) : cardinality xs ≤ markDegree xs := by
  induction xs with
  | nil => simp [cardinality, markDegree]
  | cons p rest ih =>
    have hp : p.2 ≤ p.1 := h p (by simp)
    have hr : ∀ q ∈ rest, q.2 ≤ q.1 := by
      intro q hq
      exact h q (by simp [hq])
    have ht := ih hr
    simp [cardinality, markDegree] at ht ⊢
    omega

theorem cutoff (xs : List (Nat × Nat)) (r : Nat)
    (h : ∀ p ∈ xs, p.2 ≤ p.1) (hk : markDegree xs ≤ r) :
    cardinality xs ≤ r := by
  exact Nat.le_trans (supportBound xs h) hk

theorem excludedHighCardinality (xs : List (Nat × Nat)) (r : Nat)
    (h : ∀ p ∈ xs, p.2 ≤ p.1) (hj : r < cardinality xs) :
    r < markDegree xs := by
  exact Nat.lt_of_lt_of_le hj (supportBound xs h)

-- Finite normalization of the mean-one two-point count law:
-- denominator q, masses q-1 at zero and one at q.
theorem twoPointTotalMass (q : Nat) (hq : 1 ≤ q) :
    q - 1 + 1 = q := by omega

theorem twoPointMeanNumerator (q : Nat) :
    (q - 1) * 0 + 1 * q = q := by simp

theorem twoPointMomentNumerator (q k : Nat) :
    (q - 1) * 0^(k+1) + 1 * q^(k+1) = q * q^k := by
  simp [Nat.pow_succ, Nat.mul_comm]

end Bgs.NativeSquareRootVoidJetFinite
#print axioms Bgs.NativeSquareRootVoidJetFinite.supportBound
#print axioms Bgs.NativeSquareRootVoidJetFinite.cutoff
#print axioms Bgs.NativeSquareRootVoidJetFinite.twoPointMomentNumerator
