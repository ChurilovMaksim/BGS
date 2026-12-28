import Bgs.Mathlib.TwoStepVariance

set_option autoImplicit false
open Finset Matrix
open scoped BigOperators

/-! Finite eigenbasis algebra behind TRACE374, equations (1), (2), and the
coboundary telescoping estimate (5). No actual Egorov, mixing, quantum rate,
coherent state or Heisenberg asymptotic is asserted here. -/
namespace Bgs.Trace374DiagonalTransfer

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

noncomputable def diagonalEnergy (A : Matrix ι ι ℂ) : ℝ :=
  ∑ i, ‖A i i‖ ^ 2

noncomputable def entryEnergy (A : Matrix ι ι ℂ) : ℝ :=
  ∑ i, ∑ j, ‖A i j‖ ^ 2

/-- Diagonal extraction is contractive in the entrywise Hilbert--Schmidt
square, for every matrix, not only Hermitian ones. -/
theorem diagonal_energy_le (A : Matrix ι ι ℂ) :
    diagonalEnergy A ≤ entryEnergy A := by
  unfold diagonalEnergy entryEnergy
  apply Finset.sum_le_sum
  intro i hi
  exact Finset.single_le_sum (fun j hj => sq_nonneg (‖A i j‖)) (Finset.mem_univ i)

/-- All diagonal phases of modulus at most one obey the same trace bound.
Allowing arbitrary phases makes the estimate uniform over time in an eigenbasis. -/
theorem trace_phase_sq_le (A : Matrix ι ι ℂ) (z : ι → ℂ)
    (hz : ∀ i, ‖z i‖ ≤ 1) :
    ‖(Matrix.diagonal z * A).trace‖ ^ 2 ≤
      (Fintype.card ι : ℝ) * diagonalEnergy A := by
  have htrace : (Matrix.diagonal z * A).trace = ∑ i, z i * A i i := by
    simp only [Matrix.trace, Matrix.diag, Matrix.diagonal_mul]
  have hzsum : (∑ i, ‖z i‖ ^ 2) ≤ (Fintype.card ι : ℝ) := by
    calc
      (∑ i, ‖z i‖ ^ 2) ≤ ∑ _i : ι, (1 : ℝ) := by
        apply Finset.sum_le_sum
        intro i hi
        simpa using pow_le_pow_left₀ (norm_nonneg (z i)) (hz i) 2
      _ = _ := by simp
  rw [htrace]
  have hcs := Bgs.Mathlib.norm_sum_mul_sq_le (Finset.univ : Finset ι) z (fun i => A i i)
  unfold diagonalEnergy
  exact hcs.trans (mul_le_mul_of_nonneg_right hzsum (Finset.sum_nonneg fun i hi => sq_nonneg (‖A i i‖)))

/-- Normalized version of the deterministic eigenangle Cauchy bound. -/
theorem normalized_trace_phase_sq_le (A : Matrix ι ι ℂ) (z : ι → ℂ)
    (hz : ∀ i, ‖z i‖ ≤ 1) (hc : 0 < Fintype.card ι) :
    ‖(Matrix.diagonal z * A).trace / (Fintype.card ι : ℂ)‖ ^ 2 ≤
      diagonalEnergy A / (Fintype.card ι : ℝ) := by
  have hc' : 0 < (Fintype.card ι : ℝ) := by exact_mod_cast hc
  rw [norm_div, Complex.norm_natCast, div_pow]
  calc
    _ ≤ ((Fintype.card ι : ℝ) * diagonalEnergy A) / (Fintype.card ι : ℝ)^2 :=
      div_le_div_of_nonneg_right (trace_phase_sq_le A z hz) (sq_nonneg _)
    _ = _ := by field_simp [hc'.ne'] <;> ring

/-- Conjugation by diagonal unit-modulus phases leaves every diagonal entry
unchanged. This is the exact invariance used before time averaging. -/
theorem diagonal_conj_phase (A : Matrix ι ι ℂ) (z : ι → ℂ)
    (hz : ∀ i, ‖z i‖ = 1) (i : ι) :
    (Matrix.diagonal (fun j => star (z j)) * A * Matrix.diagonal z) i i = A i i := by
  have huu : z i * star (z i) = 1 := by
    have h := Complex.mul_conj (z i)
    rw [Complex.normSq_eq_norm_sq, hz i] at h
    simpa [Complex.star_def] using h
  simp only [Matrix.mul_diagonal, Matrix.diagonal_mul]
  calc
    _ = (z i * star (z i)) * A i i := by ring
    _ = _ := by rw [huu, one_mul]

/-- An arbitrary finite sequence of diagonal phase conjugations has precisely
the original diagonal after averaging. The sequence need not be independent. -/
theorem average_diagonal_eq (A : Matrix ι ι ℂ) (z : ℕ → ι → ℂ)
    (hz : ∀ j i, ‖z j i‖ = 1) (m : ℕ) (hm : 0 < m) (i : ι) :
    (∑ j ∈ Finset.range m,
       (Matrix.diagonal (fun k => star (z j k)) * A * Matrix.diagonal (z j)) i i) / (m : ℂ)
      = A i i := by
  have hm' : (m : ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  have hsum : (∑ j ∈ Finset.range m,
      (Matrix.diagonal (fun k => star (z j k)) * A * Matrix.diagonal (z j)) i i) =
        (m : ℂ) * A i i := by
    calc
      _ = ∑ j ∈ Finset.range m, A i i := by
        apply Finset.sum_congr rfl
        intro j hj
        exact diagonal_conj_phase A (z j) (hz j) i
      _ = _ := by simp [nsmul_eq_mul]
  rw [hsum]
  field_simp [hm'] <;> ring

/-- Exact telescope of scalar expectations along any finite orbit. -/
theorem difference_telescope (b : ℕ → ℂ) (m : ℕ) :
    (∑ j ∈ Finset.range m, (b j - b (j + 1))) = b 0 - b m := by
  induction m with
  | zero => simp
  | succ m ih => rw [Finset.sum_range_succ, ih]; ring

/-- Bound for averaged coboundary expectations. Only endpoint norms are needed,
so neither mixing nor decorrelation is a hidden premise. -/
theorem coboundary_average_norm_le (b : ℕ → ℂ) (m : ℕ) (M : ℝ)
    (hb0 : ‖b 0‖ ≤ M) (hbm : ‖b m‖ ≤ M) :
    ‖(∑ j ∈ Finset.range m, (b j - b (j + 1))) / (m : ℂ)‖ ≤ 2 * M / (m : ℝ) := by
  rw [difference_telescope, norm_div, Complex.norm_natCast]
  apply div_le_div_of_nonneg_right _ (by positivity)
  calc
    ‖b 0 - b m‖ ≤ ‖b 0‖ + ‖b m‖ := norm_sub_le _ _
    _ ≤ M + M := add_le_add hb0 hbm
    _ = 2 * M := by ring

/-- Arbitrary selected times and nonnegative weights: square-sum the
pointwise error without probabilistic assumptions. -/
theorem selected_weighted_error_sq_le {α : Type*} (s : Finset α)
    (w : α → ℝ) (err : α → ℂ) (ε : ℝ)
    (hw : ∀ a ∈ s, 0 ≤ w a) (he : ∀ a ∈ s, ‖err a‖ ≤ ε) :
    (∑ a ∈ s, w a * ‖err a‖ ^ 2) ≤ (∑ a ∈ s, w a) * ε^2 := by
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro a ha
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) (he a ha) 2) (hw a ha)

#print axioms diagonal_energy_le
#print axioms trace_phase_sq_le
#print axioms normalized_trace_phase_sq_le
#print axioms diagonal_conj_phase
#print axioms average_diagonal_eq
#print axioms difference_telescope
#print axioms coboundary_average_norm_le
#print axioms selected_weighted_error_sq_le
end Bgs.Trace374DiagonalTransfer
