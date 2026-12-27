import Mathlib.Tactic

/-! Narrow arithmetic/positivity kernels for FLOW-009–012.
No GUE law, Möbius quotient stochastic limit, diffusion comparison, or
dimension-uniform derivative estimates are formalized here.
-/
namespace Bgs.Flow009012Elementary

/-- FLOW-009 contraction on the largest allowed centering disk. -/
theorem chart_contraction :
    (3:ℚ)/4+2*(1/128)*(2-1/128)/(1-1/128)^2 < 1 := by norm_num

theorem chart_maps_disk :
    (1:ℚ)/8+3/4+2*(1/128)/(1-1/128) < 1 := by norm_num

theorem chart_displacement : (4:ℚ)*(1/128)/(1-1/128)<1/4 := by norm_num

/-- FLOW-009 covariance and drift constant budgets, after the analytic
Cauchy-Schwarz and norm estimates. -/
theorem v_budget : ((5:ℚ)/4*(3/2)+1/2)/(3/4)^2 < 5 := by norm_num

theorem drift_budget : (2:ℕ)*26+2*4+5<80 := by norm_num

theorem p2_budget : (6:ℕ)+52+24+5+20+15<150 := by norm_num

/-- FLOW-011 P15: consequence of a global nonnegative Taylor quadratic.
The hypothesis is precisely the upper quadratic obtained from the
second-derivative bound for a nonnegative function. -/
theorem positive_taylor_quadratic (f d M : ℝ) (hM : 0 < M)
    (h : ∀ s : ℝ, 0 ≤ f+d*s+M*s^2/2) :
    d^2 ≤ 2*M*f := by
  have hs := h (-d/M)
  have he : f+d*(-d/M)+M*(-d/M)^2/2 = f-d^2/(2*M) := by
    field_simp [ne_of_gt hM] <;> ring
  rw [he] at hs
  have hd : d^2/(2*M) ≤ f := by linarith
  have hh := (div_le_iff₀ (show 0 < 2*M by positivity)).mp hd
  simpa [mul_comm] using hh

/-- FLOW-011/012 exact rational arithmetic of polynomial schedule. -/
theorem step_schedule : (34:ℚ)+4*(-26/3)=(-2/3) := by norm_num

theorem weak_error_powers :
    (-2:ℚ)/3+9-26/3 = -1/3 ∧
    (-2:ℚ)/3+10-2*(26/3) = -8 ∧
    (4:ℚ)-26/3 = -14/3 ∧
    (9:ℚ)-2*(26/3) = -25/3 := by norm_num

end Bgs.Flow009012Elementary
