import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

-- Only finite scalar kernels; no graph analytic estimates formalized here.
theorem exponent_strict {η δ : ℝ} (hη : 0 < η) (hδ : δ < η/(1+η)) :
  1-(1-δ)*(1+η) < 0 := by
  have hp : (0:ℝ) < 1+η := by linarith
  have h := (lt_div_iff₀ hp).mp hδ
  nlinarith

theorem excess_branch_count {k m b : ℕ} (h : b ≤ m-k) (hm : k ≤ m) :
  b + (m-k) ≤ 2*(m-k) := by omega

theorem flat_majorant_factor {A C q : ℝ} (hA : A ≤ C) (hq : 0 ≤ q) :
  0 ≤ (C-A)*q := mul_nonneg (sub_nonneg.mpr hA) hq

theorem scalar_ratio_square {A C : ℝ} (hA : 0 ≤ A) (hAC : A ≤ C) (hC : C ≤ 1) :
  C*(1+A)^2 - A*(1+C)^2 ≥ 0 := by
  have h : 0 ≤ (C-A)*(1-A*C) := by
    apply mul_nonneg (sub_nonneg.mpr hAC)
    have hC0 : 0 ≤ C := le_trans hA hAC
    have h : A*C ≤ 1 := by
      calc
        A*C ≤ C*C := mul_le_mul_of_nonneg_right hAC hC0
        _ ≤ 1 := by nlinarith [mul_nonneg hC0 (sub_nonneg.mpr hC)]
    linarith
  nlinarith

