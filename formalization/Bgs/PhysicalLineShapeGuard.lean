import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.PhysicalLineShape

/-- Fejer kernel bounds occupancy squared even after grouping equal labels. -/
theorem atomic_square_le {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (K : ι → ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hK : ∀ i j, 0 ≤ K i j)
    (hdiag : ∀ i, K i i = 1) :
    ∑ i ∈ s, (w i)^2 ≤ ∑ i ∈ s, ∑ j ∈ s, w i*w j*K i j := by
  refine Finset.sum_le_sum (fun i hi => ?_)
  calc
    (w i)^2 = w i*w i*K i i := by rw [hdiag]; ring
    _ ≤ _ := Finset.single_le_sum (f := fun j => w i*w j*K i j)
        (fun j _ => mul_nonneg (mul_nonneg (hw _) (hw _)) (hK _ _)) hi

theorem twice_sum (n : ℕ) :
    (2:ℤ)*(∑ j ∈ Finset.range n, (j:ℤ))=(n:ℤ)*((n:ℤ)-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Nat.cast_succ]
    nlinarith

/-- Exactly the weight giving the all-start v/6 relative tangent ceiling. -/
theorem triangular_clock (n : ℕ) :
    (6:ℤ)*(∑ j ∈ Finset.range n, (j:ℤ)*((n:ℤ)-(j:ℤ))) =
      (n:ℤ)*((n:ℤ)^2-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Nat.cast_succ]
    have hsum : (∑ j ∈ Finset.range n, (j:ℤ)*((n:ℤ)+1-(j:ℤ))) =
        (∑ j ∈ Finset.range n, (j:ℤ)*((n:ℤ)-(j:ℤ))) + (∑ j ∈ Finset.range n, (j:ℤ)) := by
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      ring
    rw [hsum]
    nlinarith [twice_sum n]

/-- Exact opposite arms after two overlapping signed windows cancel, including
an empty gap and both relative orders of r and k. -/
theorem signed_sliding_arms (r k j : ℕ) :
    (if j<r then (1:ℤ) else 0)-(if k≤j ∧ j<k+r then 1 else 0) =
    (if j<min r k then 1 else 0)-(if max r k≤j ∧ j<r+k then 1 else 0) := by
  simp only [lt_min_iff, max_le_iff]
  split_ifs <;> omega

#print axioms signed_sliding_arms
#print axioms atomic_square_le
#print axioms twice_sum
#print axioms triangular_clock
end Bgs.PhysicalLineShape
