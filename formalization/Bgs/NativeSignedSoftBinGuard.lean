import Mathlib

/-!
Finite algebra behind the signed soft record. Both trace caps and the
coefficient bounds are hypotheses. No spectral, geometric or asymptotic
input, Fourier inversion or Wiener submultiplicativity is asserted here.
-/

set_option autoImplicit false
open scoped BigOperators

namespace Bgs.NativeSignedSoftBinGuard

/-- The left trace vector already includes conjugation and reversal of
the Fourier index, if required by the chosen transform convention. -/
theorem kernel_bound {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (u : ι → ℂ) (v : κ → ℂ) {K₁ K₂ : ℝ} (h₁ : 0 ≤ K₁)
    (hu : ∀ i ∈ s, ‖u i‖ ≤ K₁) (hv : ∀ j ∈ t, ‖v j‖ ≤ K₂)
    (c : ι → κ → ℂ) :
    ‖∑ i ∈ s, ∑ j ∈ t, (u i * v j) * c i j‖ ≤
      (K₁ * K₂) * ∑ i ∈ s, ∑ j ∈ t, ‖c i j‖ := by
  refine (norm_sum_le _ _).trans ?_
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  refine (norm_sum_le _ _).trans ?_
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro j hj
  rw [norm_mul, norm_mul]
  exact mul_le_mul_of_nonneg_right
    (mul_le_mul (hu i hi) (hv j hj) (norm_nonneg _) h₁) (norm_nonneg _)

/-- Exact partition, including n = 0 and either endpoint of the unit interval. -/
theorem bin_partition {R : Type*} [CommRing R] (p : R) (n : ℕ) :
    (∑ r ∈ Finset.range (n + 1),
      p ^ r * (1 - p) ^ (n - r) * (n.choose r : R)) = 1 := by
  rw [← add_pow, show p + (1 - p) = 1 by ring, one_pow]

theorem bin_nonneg (p : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1) (n r : ℕ) :
    0 ≤ p ^ r * (1 - p) ^ (n - r) * (n.choose r : ℝ) := by
  exact mul_nonneg (mul_nonneg (pow_nonneg hp _)
    (pow_nonneg (sub_nonneg.mpr hp') _)) (Nat.cast_nonneg _)

/-- The finite partition preserves the original complex sum exactly. -/
theorem signed_total {ι : Type*} (s : Finset ι) (w p : ι → ℂ) (n : ℕ) :
    (∑ r ∈ Finset.range (n + 1), ∑ i ∈ s,
      w i * (p i ^ r * (1 - p i) ^ (n - r) * (n.choose r : ℂ))) =
      ∑ i ∈ s, w i := by
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← Finset.mul_sum, bin_partition, mul_one]

/-- Apply the uniform trace cap to each bin before summing its magnitude.
In the Wiener application A and B bound the norms of p and 1-p. -/
theorem bin_variation {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (u : ι → ℂ) (v : κ → ℂ) {K₁ K₂ : ℝ}
    (h₁ : 0 ≤ K₁) (h₂ : 0 ≤ K₂)
    (hu : ∀ i ∈ s, ‖u i‖ ≤ K₁) (hv : ∀ j ∈ t, ‖v j‖ ≤ K₂)
    (n : ℕ) (A B : ℝ) (c : ℕ → ι → κ → ℂ)
    (hc : ∀ r ∈ Finset.range (n + 1),
      (∑ i ∈ s, ∑ j ∈ t, ‖c r i j‖) ≤
        A ^ r * B ^ (n - r) * (n.choose r : ℝ)) :
    (∑ r ∈ Finset.range (n + 1),
      ‖∑ i ∈ s, ∑ j ∈ t, (u i * v j) * c r i j‖) ≤
      (K₁ * K₂) * (A + B) ^ n := by
  rw [add_pow A B n, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro r hr
  exact (kernel_bound s t u v h₁ hu hv (c r)).trans
    (mul_le_mul_of_nonneg_left (hc r hr) (mul_nonneg h₁ h₂))

end Bgs.NativeSignedSoftBinGuard

#print axioms Bgs.NativeSignedSoftBinGuard.kernel_bound
#print axioms Bgs.NativeSignedSoftBinGuard.bin_partition
#print axioms Bgs.NativeSignedSoftBinGuard.bin_nonneg
#print axioms Bgs.NativeSignedSoftBinGuard.signed_total
#print axioms Bgs.NativeSignedSoftBinGuard.bin_variation
