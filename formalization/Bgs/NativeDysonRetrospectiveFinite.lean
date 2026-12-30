import Mathlib

/-! Finite algebra kernels only: no formalization of stochastic differential
operators, noncollision, count tails, holomorphic continuation, Gaussian
integration by parts, or retrospective weak-law conclusion. -/
namespace Bgs.NativeDysonRetrospectiveFinite

open Finset

theorem covariance_double_sum {n : ℕ} (x b : Fin n → ℝ) :
    ∑ i, ∑ j, (x i - x j) * (b i - b j) =
      2 * (n : ℝ) * (∑ i, x i * b i) - 2 * (∑ i, x i) * (∑ i, b i) := by
  have hinner (i : Fin n) :
      (∑ j, (x i - x j) * (b i - b j)) =
        (n : ℝ) * (x i * b i) - x i * (∑ j, b j) -
          ((∑ j, x j) * b i - ∑ j, x j * b j) := by
    simp only [sub_mul, mul_sub, sum_sub_distrib]
    rw [← mul_sum, ← sum_mul]
    simp
    rw [← mul_sum]
    ring
  simp_rw [hinner, sum_sub_distrib]
  rw [← mul_sum, ← sum_mul, ← mul_sum]
  simp
  ring

theorem covariance_opposite_order {n : ℕ} (x b : Fin n → ℝ)
    (h : ∀ i j, (x i - x j) * (b i - b j) ≤ 0) :
    (n : ℝ) * (∑ i, x i * b i) ≤ (∑ i, x i) * (∑ i, b i) := by
  have hsum : (∑ i, ∑ j, (x i - x j) * (b i - b j)) ≤ 0 := by
    exact sum_nonpos fun i _ => sum_nonpos fun j _ => h i j
  rw [covariance_double_sum] at hsum
  linarith

theorem internal_drift_cap (r total external : ℝ)
    (hint : total ≤ r*(r-1)) (hext : external ≤ 0) :
    r-1+total+external ≤ r^2-1 := by
  nlinarith

theorem gaussian_variance_cancellation (eps second dtime : ℝ)
    (h : dtime = -(eps/2)*second) :
    (eps/2)*second+dtime=0 := by linarith

theorem balanced_rational_linear_cancel (z1 z2 z3 z4 x : ℂ)
    (h : z1+z2=z3+z4) :
    (x-z1)*(x-z2)-(x-z3)*(x-z4)=z1*z2-z3*z4 := by
  linear_combination -x*h

theorem symmetric_probe_pair_constant (sa sb c : ℝ) :
    (sa+sb)*(-c^2)=-(sa+sb)*c^2 := by ring

theorem gaussian_growth_young (lam r ε : ℝ) (he : 0 < ε) :
    lam*r ≤ ε*lam^2+r^2/(4*ε) := by
  have hden : 0 < 4*ε := by positivity
  have hs : 0 ≤ (2*ε*lam-r)^2 := sq_nonneg _
  have hh : (lam*r-ε*lam^2)*(4*ε) ≤ r^2 := by nlinarith
  have ht := (le_div_iff₀ hden).2 hh
  linarith

end Bgs.NativeDysonRetrospectiveFinite
