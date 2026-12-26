import Mathlib

/-! Finite algebraic steps in marked-word comparison. Word freeness,
actual matrix echoes, spectral estimates and the canonical statistic are
outside these lemmas. -/
set_option autoImplicit false
open Finset
open scoped BigOperators
namespace Bgs.NativeMarkedWordGramGuard

theorem context_cancel {G : Type*} [Group G] (A W V R : G) :
    (A * W * R)⁻¹ * (A * V * R) = R⁻¹ * (W⁻¹ * V) * R := by group

theorem gram_error_budget {ι : Type*} (s : Finset ι) (c : ι → ℂ)
    (ε : ℝ) (hε : 0 ≤ ε) :
    ε * (∑ i ∈ s, ‖c i‖)^2 ≤ ε * ((s.card : ℝ) * ∑ i ∈ s, ‖c i‖^2) := by
  have h := sq_sum_le_card_mul_sum_sq (s := s) (f := fun i => ‖c i‖)
  exact mul_le_mul_of_nonneg_left h hε

#print axioms context_cancel
#print axioms gram_error_budget
end Bgs.NativeMarkedWordGramGuard
