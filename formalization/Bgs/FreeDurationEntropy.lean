import Mathlib
open scoped BigOperators

/-!
Finite algebraic guards for all-free-duration balanced pairs.
No dynamical, geometric-label-injectivity, oscillatory-kernel or asymptotic
claim. Mathlib signatures checked against documentation; local compilation
pending (no lean or lake binary on the current cloud PATH).
-/
namespace Bgs.FreeDurationEntropy

/-- Ordered selections of k distinct positions from n positions. -/
theorem ordered_choices_eq (n k : ℕ) :
    n.choose k * k.factorial = n.descFactorial k := by
  simpa [Nat.mul_comm] using (Nat.descFactorial_eq_factorial_mul_choose n k).symm

theorem ordered_choices_le (n k : ℕ) :
    n.choose k * k.factorial ≤ n ^ k := by
  rw [ordered_choices_eq]
  exact Nat.descFactorial_le_pow n k

/-- A free positive-duration composition upper count and a rooted
cyclic-order count multiply without an extra factorial loss. -/
theorem duration_permutation_entropy (m k : ℕ) :
    (m - 1).choose (k - 1) * (k - 1).factorial ≤ m ^ (k - 1) := by
  calc
    (m - 1).choose (k - 1) * (k - 1).factorial ≤
        (m - 1) ^ (k - 1) := ordered_choices_le _ _
    _ ≤ m ^ (k - 1) := Nat.pow_le_pow_left (Nat.sub_le m 1) (k - 1)

/-- Uniform finite geometric upper bound, including n=0. -/
theorem finite_geometric_bound (r : ℝ) (n : ℕ)
    (h0 : 0 ≤ r) (h1 : r < 1) :
    (∑ j ∈ Finset.range n, r ^ j) ≤ 1 / (1 - r) := by
  have ht : (∑ j ∈ Finset.range n, r ^ j) * (1 - r) = 1 - r ^ n := by
    calc
      (∑ j ∈ Finset.range n, r ^ j) * (1 - r) =
          -((∑ j ∈ Finset.range n, r ^ j) * (r - 1)) := by ring
      _ = 1 - r ^ n := by
        rw [geom_sum_mul]
        ring
  apply (le_div_iff₀ (sub_pos.mpr h1)).2
  rw [ht]
  exact sub_le_self _ (pow_nonneg h0 _)

/-- Finite geometric tail bound suitable for summing the selected family over
all admitted values of k, once the per-k estimate is available. -/
theorem finite_geometric_tail_bound (r : ℝ) (k₀ n : ℕ)
    (h0 : 0 ≤ r) (h1 : r < 1) :
    (∑ j ∈ Finset.range n, r ^ (k₀ + j)) ≤ r ^ k₀ / (1 - r) := by
  calc
    (∑ j ∈ Finset.range n, r ^ (k₀ + j)) =
        r ^ k₀ * (∑ j ∈ Finset.range n, r ^ j) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      rw [pow_add]
    _ ≤ r ^ k₀ * (1 / (1 - r)) :=
      mul_le_mul_of_nonneg_left (finite_geometric_bound r n h0 h1) (pow_nonneg h0 _)
    _ = r ^ k₀ / (1 - r) := by ring

end Bgs.FreeDurationEntropy

#print axioms Bgs.FreeDurationEntropy.ordered_choices_eq
#print axioms Bgs.FreeDurationEntropy.ordered_choices_le
#print axioms Bgs.FreeDurationEntropy.duration_permutation_entropy
#print axioms Bgs.FreeDurationEntropy.finite_geometric_bound
#print axioms Bgs.FreeDurationEntropy.finite_geometric_tail_bound
