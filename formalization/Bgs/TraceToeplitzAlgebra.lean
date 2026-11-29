import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Complex.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
# Finite Toeplitz algebra behind the full-spectrum trace criterion

This file checks the trace normalization and Hermitian symmetry of the
sampling matrix. For the TRACE-005 Fourier transform the required kernel
symmetry follows by complex conjugation under the integral for a real
test. No determinantal formula, positivity, or limit is formalized here.
-/

open scoped ComplexConjugate BigOperators

namespace Bgs.TraceToeplitzAlgebra

noncomputable def sample (n : ℕ) (F : ℝ → ℂ) :
    Fin n → Fin n → ℂ :=
  fun i j => (n : ℂ)⁻¹ * F (((i : ℝ) - (j : ℝ)) / (n : ℝ))

theorem sample_hermitian_entries (n : ℕ) (F : ℝ → ℂ)
    (hF : ∀ t, F (-t) = conj (F t)) (i j : Fin n) :
    conj (sample n F j i) = sample n F i j := by
  change conj ((n : ℂ)⁻¹ * F (((j : ℝ) - (i : ℝ)) / (n : ℝ))) =
    (n : ℂ)⁻¹ * F (((i : ℝ) - (j : ℝ)) / (n : ℝ))
  rw [map_mul, map_inv₀, Complex.conj_natCast, ← hF]
  congr 2
  ring

theorem sample_trace {n : ℕ} (hn : n ≠ 0) (F : ℝ → ℂ) :
    (∑ i : Fin n, sample n F i i) = F 0 := by
  have h : (n : ℂ) ≠ 0 := by exact_mod_cast hn
  simp only [sample, sub_self, zero_div, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp

end Bgs.TraceToeplitzAlgebra

#print axioms Bgs.TraceToeplitzAlgebra.sample_hermitian_entries
#print axioms Bgs.TraceToeplitzAlgebra.sample_trace
