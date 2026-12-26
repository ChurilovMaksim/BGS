import Mathlib

/-!
Finite algebraic guards for central marked-word accumulation and
intrinsic temporal-defect cycle entropy. Analytic, topological and
hyperbolic estimates remain outside this module. Uncompiled draft.
-/

open scoped BigOperators

namespace Bgs

/-- Coordinatewise duration balance gives the intrinsic time syndrome
    with the sign d = target gap - source gap. -/
theorem native_time_syndrome_sign {ι : Type*} (s : Finset ι)
    (b gs gt : ι → ℤ)
    (h : ∀ i ∈ s, b i + gs i - gt i = 0) :
    (∑ i ∈ s, (gt i - gs i)) = ∑ i ∈ s, b i := by
  apply Finset.sum_congr rfl
  intro i hi
  linarith [h i hi]

/-- Summing window-local return losses is controlled by the maximal
    total weight of windows containing a date. -/
theorem native_weighted_return_accumulation {ι κ : Type*}
    (dates : Finset ι) (windows : Finset κ)
    (w : κ → ι → ℝ) (b : ι → ℝ) (C : ℝ)
    (h : ∀ i ∈ dates, (∑ j ∈ windows, w j i) ≤ C) :
    (∑ j ∈ windows, ∑ i ∈ dates, w j i * (b i)^2) ≤
      C * (∑ i ∈ dates, (b i)^2) := by
  rw [Finset.sum_comm, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [← Finset.sum_mul]
  exact mul_le_mul_of_nonneg_right (h i hi) (sq_nonneg _)

/-- Good marks dominate the possible heat-cycle factor when the
    cycle-size cutoff is chosen sufficiently large. -/
theorem native_bounded_connector_entropy
    (k B c eta x : ℝ)
    (hk : 0 ≤ k) (hB : 0 ≤ B) (hBk : B ≤ k)
    (hc : 0 < c) (he : 0 < eta)
    (hgood : eta*k ≤ k-B)
    (hx : 0 ≤ x) (hcut : x ≤ c*eta/2) :
    -c*(k-B) + B*x ≤ -c*eta*k/2 := by
  have h1 := mul_le_mul_of_nonneg_left hgood (le_of_lt hc)
  have h2 := mul_le_mul_of_nonneg_right hBk hx
  have h3 := mul_le_mul_of_nonneg_left hcut hk
  nlinarith only [h1,h2,h3]

theorem native_quarter_power_margin (a : ℚ) (ha : a < 1/4) :
    2*a < 1/2 ∧ 0 < 1-2*a := by constructor <;> linarith

theorem native_sixth_power_margin (a : ℚ) (ha : a < 1/6) :
    4*a < 1-2*a := by linarith

/-- The finite Fourier-duality step bounds a paired sum by the
    supplied character sup norm times the test l1 norm. -/
theorem native_fourier_character_pair_bound {ι : Type*}
    (s : Finset ι) (a f : ι → ℝ) (M : ℝ)
    (h : ∀ i ∈ s, |f i| ≤ M) :
    (∑ i ∈ s, |a i| * |f i|) ≤ M*(∑ i ∈ s, |a i|) := by
  calc
    (∑ i ∈ s, |a i| * |f i|) ≤ ∑ i ∈ s, M * |a i| := by
      apply Finset.sum_le_sum
      intro i hi
      have hh := mul_le_mul_of_nonneg_right (h i hi) (abs_nonneg (a i))
      simpa only [mul_comm] using hh
    _ = M*(∑ i ∈ s, |a i|) := by rw [Finset.mul_sum]

/-- A fixed orientation in the physical far mask supplies the
    signed contour exponent margin. -/
theorem native_contour_orientation_margin (x dist R : ℝ)
    (hR : 0 ≤ R) (h : dist/3 ≤ x) :
    -R*x ≤ -R*dist/3 := by
  have hh := mul_le_mul_of_nonneg_left h hR
  linarith

#print axioms native_fourier_character_pair_bound
#print axioms native_contour_orientation_margin

#print axioms native_time_syndrome_sign
#print axioms native_weighted_return_accumulation
#print axioms native_bounded_connector_entropy
#print axioms native_quarter_power_margin
#print axioms native_sixth_power_margin

end Bgs
