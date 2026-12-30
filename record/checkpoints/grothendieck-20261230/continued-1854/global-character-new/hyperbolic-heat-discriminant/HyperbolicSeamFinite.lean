import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Sqrt

-- Bounded/scalar kernels only; no analytic limits formalized.
theorem pell_margin : (49/100:ℚ)^2*((19/20:ℚ)^2+(9/10:ℚ)^2+(3/4:ℚ)^2)-1/4 = 118491/400000 := by norm_num

theorem pell_bracket9 : 1-(86/1000:ℚ)^2*9*(413/1000:ℚ)-1/1000 > 19/20 := by norm_num

theorem pell_bracket23 : 1-(86/1000:ℚ)^2*23*(413/1000:ℚ)-1/1000 > 9/10 := by norm_num

theorem pell_bracket69 : 1-(86/1000:ℚ)^2*69*(413/1000:ℚ)-1/1000 > 3/4 := by norm_num

theorem positive_inner_interval {b δ x : ℝ} (hb : 0 ≤ b) (hx : 1-δ ≤ x) (hx' : x ≤ 1+δ) : b*x ≤ b*(1+δ) ∧ 2*b*(1-δ) ≤ 2*b*x := by
  constructor <;> nlinarith [mul_nonneg hb (sub_nonneg.mpr hx), mul_nonneg hb (sub_nonneg.mpr hx')]

theorem positive_outer_interval {b δ x : ℝ} (hb : 0 ≤ b) (hx : 1-δ ≤ x) (hx' : x ≤ 1+δ) : b*(1-δ) ≤ b*x ∧ 2*b*x ≤ 2*b*(1+δ) := by
  constructor <;> nlinarith [mul_nonneg hb (sub_nonneg.mpr hx), mul_nonneg hb (sub_nonneg.mpr hx')]

theorem radial_sign_margin : (1:ℝ)/(3+2*Real.sqrt 2) > 1/8 := by
  have h : Real.sqrt (2:ℝ) < 2 := by
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num), Real.sqrt_nonneg (2:ℝ)]
  have hp : (0:ℝ) < 3+2*Real.sqrt 2 := by positivity
  apply (div_lt_div_iff₀ (show (0:ℝ) < 8 by norm_num) hp).2
  linarith

theorem weighted_amgm {k x y : ℝ} (hk : 0 ≤ k) : k * (x*y) ≤ k * (x*x+y*y)/2 := by
  have h : 0 ≤ (x-y)^2 := sq_nonneg _
  nlinarith [mul_nonneg hk h]

theorem centered_stop_loss_scalar {x k : ℝ} (hk : 0 ≤ k) : max (x-k) 0 ≥ max x 0 - k := by
  by_cases hx : x ≤ 0
  · rw [max_eq_right hx]
    linarith [le_max_right (x-k) 0]
  · rw [max_eq_left (le_of_lt (lt_of_not_ge hx))]
    exact le_max_left (x-k) 0

theorem narrow_pointwise_margin {R : ℝ} (hr : 0 < R) (hr' : R < 3) : 3/(8*R)-1/16 > 1/16 := by
  have h : (1:ℝ)/8 < 3/(8*R) := by
    apply (div_lt_div_iff₀ (by norm_num : (0:ℝ)<8) (by positivity : (0:ℝ)<8*R)).2
    linarith
  linarith

theorem narrow_mixture_margin {R : ℝ} (hr : 0 < R) (hr' : R^2 < 8) : 1/(4*R^2) > 1/32 := by
  apply (div_lt_div_iff₀ (by norm_num : (0:ℝ)<32) (by positivity : (0:ℝ)<4*R^2)).2
  nlinarith
