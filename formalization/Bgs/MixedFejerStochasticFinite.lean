import Mathlib

/-!
Finite algebra guards for mixed Weyl overlap and Fejér eigenvalue tails.
No semiclassical trace, spectral projection, or matrix norm estimate
is asserted formalized. Uncompiled draft.
-/

open scoped BigOperators

namespace Bgs

/-- An entry cap converts a positive total mass to a squared-mass cap. -/
theorem stochastic_square_cap {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (ε : ℝ) (h0 : ∀ i ∈ s, 0 ≤ x i) (hε : ∀ i ∈ s, x i ≤ ε) :
    (∑ i ∈ s, x i^2) ≤ ε * (∑ i ∈ s, x i) := by
  calc
    (∑ i ∈ s, x i^2) ≤ ∑ i ∈ s, ε * x i := by
      apply Finset.sum_le_sum
      intro i hi
      have hh := mul_le_mul_of_nonneg_right (hε i hi) (h0 i hi)
      simpa [pow_two] using hh
    _ = ε * (∑ i ∈ s, x i) := by rw [Finset.mul_sum]

/-- High entries have cap ε; low-low entries have ordinary cap one.
    Separate total mass hypotheses supply the physical counts. -/
theorem stochastic_high_low_square_cap {ι : Type*}
    (hi lo : Finset ι) (x : ι → ℝ) (ε D K : ℝ)
    (hε0 : 0 ≤ ε)
    (hhi0 : ∀ i ∈ hi, 0 ≤ x i) (hhi : ∀ i ∈ hi, x i ≤ ε)
    (hlo0 : ∀ i ∈ lo, 0 ≤ x i) (hlo : ∀ i ∈ lo, x i ≤ 1)
    (hmhi : (∑ i ∈ hi, x i) ≤ D)
    (hmlo : (∑ i ∈ lo, x i) ≤ K) :
    (∑ i ∈ hi, x i^2) + (∑ i ∈ lo, x i^2) ≤ ε*D+K := by
  have H := stochastic_square_cap hi x ε hhi0 hhi
  have L := stochastic_square_cap lo x 1 hlo0 hlo
  have H' := mul_le_mul_of_nonneg_left hmhi hε0
  linarith

/-- The selected high-intensity subset and its remaining tail.
    The analytic spectral projection argument supplies the mass caps. -/
theorem sparse_top_tail_squared_cap {ι : Type*}
    (top rest : Finset ι) (x : ι → ℝ) (p s : ℝ)
    (hp : 0 ≤ p) (hs : 0 < s)
    (ht0 : ∀ i ∈ top, 0 ≤ x i)
    (ht : ∀ i ∈ top, x i ≤ p)
    (hr0 : ∀ i ∈ rest, 0 ≤ x i)
    (hr : ∀ i ∈ rest, x i ≤ p/s)
    (hmt : (∑ i ∈ top, x i) ≤ p)
    (hmr : (∑ i ∈ rest, x i) ≤ 1) :
    (∑ i ∈ top, x i^2) + (∑ i ∈ rest, x i^2) ≤ p^2+p/s := by
  have ht' := stochastic_square_cap top x p ht0 ht
  have hr' := stochastic_square_cap rest x (p/s) hr0 hr
  have hsp : 0 ≤ p/s := div_nonneg hp (le_of_lt hs)
  have ht'' := mul_le_mul_of_nonneg_left hmt hp
  have hr'' := mul_le_mul_of_nonneg_left hmr hsp
  nlinarith

/-- Finite exceptional eigenvalue count from a supplied centered
    squared Hilbert-Schmidt budget. No eigenvalue comparison theorem
    itself is formalized here. -/
theorem fejer_eigenvalue_tail_count {ι : Type*}
    (s : Finset ι) (val : ι → ℝ) (a t B : ℝ) (ht : 0 < t)
    (hB : (∑ i ∈ s, (val i-a)^2) ≤ B) :
    ((s.filter fun i => a+t ≤ val i).card : ℝ)*t^2 ≤ B := by
  calc
    ((s.filter fun i => a+t ≤ val i).card : ℝ)*t^2 =
        ∑ i ∈ s.filter (fun i => a+t ≤ val i), t^2 := by
      rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ s.filter (fun i => a+t ≤ val i), (val i-a)^2 := by
      apply Finset.sum_le_sum
      intro i hi
      have hh := (Finset.mem_filter.mp hi).2
      have hgap : t ≤ val i-a := by linarith
      have hpos : 0 ≤ val i-a := by linarith
      nlinarith [mul_le_mul_of_nonneg_right hgap (le_of_lt ht),
        mul_le_mul_of_nonneg_left hgap hpos]
    _ ≤ ∑ i ∈ s, (val i-a)^2 := by
      exact Finset.sum_le_sum_of_subset_of_nonneg
        (Finset.filter_subset _ _) (fun _ _ _ => sq_nonneg _)
    _ ≤ B := hB

/-- Duration minimum implies the track-count budget. -/
theorem finite_duration_count {ι : Type*} (s : Finset ι)
    (d : ι → ℕ) (D m : ℕ)
    (hD : ∀ i ∈ s, D ≤ d i) (hm : (∑ i ∈ s, d i) = m) :
    s.card*D ≤ m := by
  calc
    s.card*D = ∑ i ∈ s, D := by simp [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ s, d i := Finset.sum_le_sum hD
    _ = m := hm

/-- Equal-size pair bins and the uniform scalar Gram floor. -/
theorem equal_bin_scalar_floor (n l : ℝ) (hn : 0 < n) (hl : 0 < l) :
    l * (n^2/l)^2/n^2 = n^2/l := by
  field_simp [hn.ne', hl.ne'] <;> ring

#print axioms equal_bin_scalar_floor

#print axioms stochastic_square_cap
#print axioms stochastic_high_low_square_cap
#print axioms sparse_top_tail_squared_cap
#print axioms fejer_eigenvalue_tail_count
#print axioms finite_duration_count

end Bgs

