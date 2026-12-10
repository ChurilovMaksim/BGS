import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! The finite spectral coupling and moment algebra for one-copy prediction. The
positive weights in the operator application are N⁻¹〈i,M_j i〉. This certificate
proves all the finite summation identities for arbitrary weights of constant
row mass; it does not formalize Anosov dynamics, POVM positivity, or a CLT. -/
namespace Bgs.EdgePredictionCutoff
open scoped BigOperators

theorem row_square_completion {I J : Type*} [Fintype I] [Fintype J]
    (w : I → J → ℝ) (t : I → ℝ) (y : J → ℝ) (q : ℝ)
    (h : ∀ i, ∑ j, w i j = q) :
    (∑ i, ∑ j, w i j * (t i - y j)^2) =
      (∑ i, ∑ j, w i j * (y j)^2)
      - 2 * (∑ i, ∑ j, w i j * t i * y j)
      + q * (∑ i, (t i)^2) := by
  classical
  calc
    _ = ∑ i, ∑ j, (w i j * (y j)^2 -
          2 * (w i j * t i * y j) + w i j * (t i)^2) := by
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib,
        ← Finset.mul_sum, ← Finset.sum_mul, h]

/-- Independently of the prior target second moment, the excess over the
spectral predictor is nonnegative for a positive eigenvalue/outcome coupling. -/
theorem finite_excess_nonneg {I J : Type*} [Fintype I] [Fintype J]
    (w : I → J → ℝ) (t : I → ℝ) (y : J → ℝ) (h : ∀ i j, 0 ≤ w i j) :
    0 ≤ ∑ i, ∑ j, w i j * (t i - y j)^2 :=
  Finset.sum_nonneg fun i _ =>
    Finset.sum_nonneg fun j _ => mul_nonneg (h i j) (sq_nonneg _)

/-- The spectral measurement puts all mass on equal estimates, attaining no excess. -/
theorem equal_on_support_zero {I J : Type*} [Fintype I] [Fintype J]
    (w : I → J → ℝ) (t : I → ℝ) (y : J → ℝ)
    (agree : ∀ i j, w i j = 0 ∨ t i = y j) :
    (∑ i, ∑ j, w i j * (t i-y j)^2) = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  rcases agree i j with hw | he <;> simp [*]

/-- Cleared integer arithmetic of the finite noncommuting replay:
   optimal risk 25/256, general POVM risk 541/1152, coupling excess 857/2304. -/
theorem rational_mse_guard :
    2*(541:Nat) = 9*25+857 ∧ 3*(13:Nat)+13*13=208 ∧
    62_677_248_600-2*56 = (62_677_248_488:Nat) := by decide

#print axioms row_square_completion
#print axioms finite_excess_nonneg
#print axioms equal_on_support_zero
#print axioms rational_mse_guard
end Bgs.EdgePredictionCutoff
