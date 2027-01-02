import Mathlib
namespace RankOneMatrixPoissonFinite

/-- Finite noncommutative mean-projector insertion after the projector average
has become scalar identity. This is not a stochastic generator formalization. -/
theorem mean_power_insertion {R : Type*} [Ring R] (U : R) (m : ℕ) :
    ∑ j ∈ Finset.range m, U^j * U^(m-j) = m • U^m := by
  calc
    ∑ j ∈ Finset.range m, U^j * U^(m-j) = ∑ _j ∈ Finset.range m, U^m := by
      apply Finset.sum_congr rfl
      intro j hj
      rw [← pow_add, Nat.add_sub_of_le (Nat.le_of_lt (Finset.mem_range.mp hj))]
    _ = m • U^m := by simp

#print axioms mean_power_insertion
end RankOneMatrixPoissonFinite
