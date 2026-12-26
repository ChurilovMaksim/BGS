import Mathlib

/-!
Finite algebra guards for mixed-cycle entropy. No orbit dynamics, Hölder
regularity, or oscillatory estimates are formalized here. This source is
a draft pending compilation in the repository's Lean environment.
-/

open scoped BigOperators

namespace Bgs

/-- Product of cycle factors after dividing out the common 2^{-q} weights. -/
theorem mixed_cycle_normalized_product {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (f : ι → ℝ)
    (h0 : ∀ i ∈ s, 0 ≤ f i) (h1 : ∀ i ∈ s, f i ≤ 1) :
    (∏ i ∈ s, f i) ≤ 1 := by
  calc
    (∏ i ∈ s, f i) ≤ ∏ i ∈ s, (1 : ℝ) :=
      Finset.prod_le_prod h0 h1
    _ = 1 := by simp

/-- A single short cycle improves the entire normalized product. -/
theorem mixed_cycle_one_small {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (f : ι → ℝ) (i : ι) (ε : ℝ)
    (hi : i ∈ s) (h0 : ∀ j ∈ s, 0 ≤ f j)
    (h1 : ∀ j ∈ s, f j ≤ 1) (hs : f i ≤ ε) :
    (∏ j ∈ s, f j) ≤ ε := by
  have he : (∏ j ∈ s.erase i, f j) ≤ 1 :=
    mixed_cycle_normalized_product (s.erase i) f
      (fun j hj => h0 j (Finset.mem_of_mem_erase hj))
      (fun j hj => h1 j (Finset.mem_of_mem_erase hj))
  calc
    (∏ j ∈ s, f j) =
        f i * ∏ j ∈ s.erase i, f j :=
      (Finset.mul_prod_erase s f hi).symm
    _ ≤ f i * 1 := mul_le_mul_of_nonneg_left he (h0 i hi)
    _ = f i := mul_one _
    _ ≤ ε := hs

/-- The rational entropy factor from one row integral, its 25 colors,
    and the maximal canonical clock ratio 7/4. -/
theorem mixed_cycle_color_ratio :
    (7 / 4 : ℚ) * 25 * (17 / 2500) = 119 / 400 := by
  norm_num

/-- Rational safety margin for the per-mark cost of an independent long center.
    The separate analytic estimate exp(0.51) < 5/3 is not formalized here. -/
theorem mixed_cycle_long_center_margin :
    (119 / 400 : ℚ) * (5 / 3) < 1 / 2 := by
  norm_num

/-- Rational bound for the exponential series at 51/100, obtained by
    bounding its tail after degree four with a geometric ratio 51/600.
    The analytic comparison to the exponential is separate. -/
theorem mixed_cycle_exponential_series_rational_bound :
    let x : ℚ := 51 / 100
    1 + x + x^2/2 + x^3/6 + x^4/24 +
      (x^5/120) / (1-x/6) < 5/3 := by
  norm_num

/-- Algebraic endpoint evaluation of the antiderivative of
    (1-2t)^(2d). This is only the endpoint identity, not an
    integration theorem or a formalization of the cycle count. -/
theorem matching_even_beta_endpoints (d : ℕ) :
    ((1 : ℚ) ^ (2*d+1) - (-1 : ℚ) ^ (2*d+1)) /
      (2 * (2*(d : ℚ)+1)) = 1 / (2*(d : ℚ)+1) := by
  have hsign : (-1 : ℚ) ^ (2*d+1) = -1 := by
    rw [pow_succ, pow_mul]
    norm_num
  have hd : (2*(d : ℚ)+1) ≠ 0 := by positivity
  rw [hsign, one_pow]
  field_simp [hd] <;> ring

#print axioms mixed_cycle_normalized_product
#print axioms mixed_cycle_one_small
#print axioms mixed_cycle_color_ratio
#print axioms mixed_cycle_long_center_margin
#print axioms mixed_cycle_exponential_series_rational_bound
#print axioms matching_even_beta_endpoints

end Bgs
