import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! Algebraic kernel of the maximal-common-arc trace calculation.
This module does not formalize the counting of alignments, the Markov mixing
estimate, or the full Heisenberg trace problem. -/

namespace Bgs.HeisenbergArcAlgebra

open scoped BigOperators

variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [CommRing R]

omit [Fintype ι] in
theorem doubleMismatch_mask (u v l k : ι) (w : R) :
    (if u ≠ v ∧ l ≠ k then w else 0) =
      w - (if u = v then w else 0) - (if l = k then w else 0)
        + (if u = v ∧ l = k then w else 0) := by
  by_cases h : u = v <;> by_cases h' : l = k <;> simp [h, h']

/-- A mismatch at the first unused letter kills the constant chain term,
given column orthogonality. `rest` includes all other endpoint restrictions
and can contain an arbitrary signed contraction of the unused strings. -/
theorem mismatch_column_cancellation
    (left dual rest : ι → ι → R)
    (orthogonal : ∀ u v, u ≠ v → ∑ b, left b u * dual b v = 0) :
    (∑ b, ∑ u, ∑ v,
      if u ≠ v then (left b u * dual b v) * rest u v else 0) = 0 := by
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro u _
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro v _
  by_cases huv : u = v
  · simp [huv]
  · simp only [if_pos huv]
    rw [← Finset.sum_mul, orthogonal u v huv, zero_mul]

#print axioms doubleMismatch_mask
#print axioms mismatch_column_cancellation

end Bgs.HeisenbergArcAlgebra
