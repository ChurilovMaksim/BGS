import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Finite algebra of weighted recentering and a quantile change of clock.
The continuum Fourier and transport estimates are outside this module's scope. -/
namespace BandlimitedWindingFinite
open scoped BigOperators

variable {ι : Type*} [Fintype ι]

/-- Weighted squared error about a non-weighted center separates exactly into
weighted centered variance and squared center mismatch. -/
theorem weighted_center_identity (w x : ι → ℝ) (μ a : ℝ)
    (hm : ∑ i, w i * (x i - μ) = 0) :
    ∑ i, w i * (x i - a)^2 = (∑ i, w i * (x i - μ)^2) + (∑ i, w i) * (μ-a)^2 := by
  calc
    ∑ i, w i * (x i - a)^2 = ∑ i, (w i * (x i - μ)^2 + (2*(μ-a))*(w i*(x i-μ)) + w i*(μ-a)^2) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul, hm, mul_zero, add_zero]

/-- Thus recentering at the actual weighted mean never increases the variance. -/
theorem weighted_center_minimal (w x : ι → ℝ) (μ a : ℝ)
    (hm : ∑ i, w i * (x i - μ) = 0) (hw : 0 ≤ ∑ i, w i) :
    (∑ i, w i * (x i - μ)^2) ≤ ∑ i, w i * (x i - a)^2 := by
  rw [weighted_center_identity w x μ a hm]
  exact le_add_of_nonneg_right (mul_nonneg hw (sq_nonneg _))

/-- A bounded density weights a centered error by at most its density cap. -/
theorem weighted_cap (w x : ι → ℝ) (C a : ℝ) (hw : ∀ i, w i ≤ C) :
    (∑ i, w i * (x i - a)^2) ≤ C * ∑ i, (x i - a)^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  exact mul_le_mul_of_nonneg_right (hw i) (sq_nonneg _)

/-- Positive lower slope transfers a transformed displacement back to the original chart. -/
theorem inverse_displacement_sq (c d e : ℝ) (hc : 0 < c) (hd : 0 ≤ d)
    (he : c*d ≤ e) : c^2*d^2 ≤ e^2 := by
  have hcd : 0 ≤ c*d := mul_nonneg hc.le hd
  have hpos : 0 ≤ e + c*d := add_nonneg (hcd.trans he) hcd
  have hh := mul_nonneg (sub_nonneg.mpr he) hpos
  nlinarith only [hh]

#print axioms weighted_center_identity
#print axioms weighted_center_minimal
#print axioms weighted_cap
#print axioms inverse_displacement_sq
end BandlimitedWindingFinite
