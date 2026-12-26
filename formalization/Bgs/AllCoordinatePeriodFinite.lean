import Mathlib

/-!
Finite algebra guard for all-coordinate period cancellation.
A missing centered factor kills its complete finite-coordinate sum.
The two-coordinate expansion is an exact finite illustration, not a
claim that the analytic full-period theorem has been formalized.
Draft pending Lean compilation.
-/

open scoped BigOperators

namespace Bgs

/-- All other coordinates may be encoded by a single finite type A.
    If one coordinate has zero mean at every fixed A, any weight
    independent of that coordinate integrates to zero. -/
theorem period_missing_coordinate {A B : Type*} [Fintype A] [Fintype B]
    (F : A → B → ℂ) (g : A → ℂ)
    (h : ∀ a, (∑ b, F a b) = 0) :
    (∑ a, ∑ b, g a * F a b) = 0 := by
  calc
    (∑ a, ∑ b, g a * F a b) =
        ∑ a, g a * (∑ b, F a b) := by
      refine Finset.sum_congr rfl ?_
      intro a _
      rw [Finset.mul_sum]
    _ = 0 := by simp [h]

/-- Exact expansion: if every row and column has zero mean, all
    terms except the product of both deviations disappear. -/
theorem period_two_coordinate_centered_expansion
    {A B : Type*} [Fintype A] [Fintype B]
    (F : A → B → ℂ) (e : A → ℂ) (g : B → ℂ)
    (hrow : ∀ a, (∑ b, F a b) = 0)
    (hcol : ∀ b, (∑ a, F a b) = 0) :
    (∑ a, ∑ b, F a b * (1 + e a) * (1 + g b)) =
      ∑ a, ∑ b, F a b * e a * g b := by
  have h0 : (∑ a, ∑ b, F a b) = 0 := by simp [hrow]
  have he : (∑ a, ∑ b, e a * F a b) = 0 :=
    period_missing_coordinate F e hrow
  have hg : (∑ a, ∑ b, g b * F a b) = 0 := by
    rw [Finset.sum_comm]
    exact period_missing_coordinate (fun b a => F a b) g hcol
  calc
    (∑ a, ∑ b, F a b * (1 + e a) * (1 + g b)) =
        ∑ a, ∑ b, (F a b + e a * F a b + g b * F a b +
                    F a b * e a * g b) := by
      refine Finset.sum_congr rfl ?_
      intro a _
      refine Finset.sum_congr rfl ?_
      intro b _
      ring
    _ = ∑ a, ∑ b, F a b * e a * g b := by
      simp only [Finset.sum_add_distrib, h0, he, hg, zero_add]

theorem period_unsigned_entropy_ratio :
    (25 : ℚ) * (7/4) / 48 = 175/192 := by norm_num

theorem period_unsigned_entropy_strict :
    (175/192 : ℚ) < 1 := by norm_num

/-- N centers, k ≥ 3 factors of N^(-3/8). -/
theorem period_center_entropy_exponent (k : ℝ) (hk : 3 ≤ k) :
    1 - (3/8)*k ≤ -(1/8) := by linarith

theorem period_growing_rank_exponent :
    (1/3 : ℚ) - 3/8 = -(1/24) := by norm_num

/-- Per-row mixed-density gain for q ≥ 3 in the raw-area envelope. -/
theorem raw_period_row_exponent (q : ℝ) (hq : 3 ≤ q) :
    (7/2)*(49/100)*(q-1) ≥ (11/10)*q := by linarith

#print axioms period_missing_coordinate
#print axioms period_two_coordinate_centered_expansion
#print axioms period_unsigned_entropy_ratio
#print axioms period_unsigned_entropy_strict
#print axioms period_center_entropy_exponent
#print axioms period_growing_rank_exponent
#print axioms raw_period_row_exponent

end Bgs
