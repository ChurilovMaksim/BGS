import Mathlib.Algebra.Order.Rearrangement
import Mathlib.Tactic

/-! Finite rearrangement kernels for coherent trace attainment.
No stationary or weak-limit statements are formalized. -/

open scoped BigOperators

namespace Bgs.BraggAttainment

variable {ι : Type*} [Fintype ι]

theorem sorted_mass_maximum (d w : ι → ℝ) (h : Monovary d w)
    (σ : Equiv.Perm ι) :
    ∑ i, d i * w (σ i) ≤ ∑ i, d i * w i :=
  h.sum_mul_comp_perm_le_sum_mul

theorem upper_arc_capacity (d w top : ι → ℝ) (a : ℝ)
    (htop : ∀ i, top i = 0 ∨ top i = 1)
    (hd : ∀ i, 0 ≤ d i ∧ d i ≤ 1)
    (outside : ∀ i, top i = 0 → w i ≤ a)
    (inside : ∀ i, top i = 1 → a ≤ w i)
    (hmass : ∑ i, d i = ∑ i, top i) :
    ∑ i, d i * w i ≤ ∑ i, top i * w i := by
  have guard : (∑ i, d i * (w i - a)) ≤ ∑ i, top i * (w i - a) := by
    refine Finset.sum_le_sum fun i _ => ?_
    rcases htop i with h | h
    · simp only [h, zero_mul]
      exact mul_nonpos_of_nonneg_of_nonpos (hd i).1 (sub_nonpos.mpr (outside i h))
    · simp only [h, one_mul]
      exact mul_le_of_le_one_left (sub_nonneg.mpr (inside i h)) (hd i).2
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hmass] at guard
  linarith

#print axioms sorted_mass_maximum
#print axioms upper_arc_capacity

end Bgs.BraggAttainment
