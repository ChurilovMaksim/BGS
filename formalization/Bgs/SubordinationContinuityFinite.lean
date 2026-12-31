import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

-- Only finite scalar algebra/inequalities; not the contour, expectations or convergence.
theorem angular_jacobian_rewrite {k u v : ℝ} (hd : 1+k*u ≠ 0) :
  ((1+k*u)^2+(k*v)^2)/(1+k*u) = 2-1/(1+k*u)+k^2*(u^2+v^2)/(1+k*u) := by
  field_simp
  ring

theorem denominator_lower {k P b x u : ℝ} (hk : 0 ≤ k) (hx : 0 < x)
    (hr : x = b+k*P) (hu : -P/x ≤ u) : b/x ≤ 1+k*u := by
  have h := mul_le_mul_of_nonneg_left hu hk
  rw [div_le_iff₀ hx] at *
  nlinarith

theorem energy_bound {k P b x d z : ℝ} (hk : 0 < k) (hb : 0 < b) (hx : 0 < x)
    (hr : x = b+k*P) (hp : 0 ≤ P) (hd : b/x ≤ d) (hz : z ≤ (P/x)^2) :
    k^2*z/d ≤ x/b := by
  have hdpos : 0 < d := lt_of_lt_of_le (by positivity : 0 < b/x) hd
  have hratio : 0 ≤ k*P/x ∧ k*P/x ≤ 1 := by
    constructor
    · positivity
    · apply (div_le_iff₀ hx).2
      linarith
  have hsq : (k*P/x)^2 ≤ 1 := by
    nlinarith [hratio.1, hratio.2, mul_nonneg hratio.1 (sub_nonneg.mpr hratio.2)]
  have hnum : k^2*z ≤ 1 := by
    calc
      k^2*z ≤ k^2*(P/x)^2 := mul_le_mul_of_nonneg_left hz (sq_nonneg _)
      _ = (k*P/x)^2 := by ring
      _ ≤ 1 := hsq
  apply (div_le_div_iff₀ hdpos hb).2
  have hd' := (div_le_iff₀ hx).1 hd
  nlinarith [mul_le_mul_of_nonneg_right hnum (le_of_lt hb)]

theorem bad_root_comparison {x y B : ℝ} (hxy : x ≤ y) (hx : 2*B < x) : x ≤ 2*(y-B) := by linarith

theorem weighted_total_identity {k x f m : ℝ} (h1 : f = k-x) (h2 : m = 2*f) : m = 2*k-2*x := by linarith
