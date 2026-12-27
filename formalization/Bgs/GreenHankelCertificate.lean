import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! A genuine continuous positive-defect-measure implication, plus finite algebraic
certificates for its moment hierarchy. This file does not formalize the sine process,
Green characterization, analytic-disc construction, or a native spectral limit. -/
noncomputable section
open MeasureTheory
open scoped BigOperators

namespace Bgs.GreenHankel

/-- All-real quadratic positivity implies the exact two-by-two Hankel determinant. -/
theorem quadratic_psd {v a b : ℝ} (hv : 0 ≤ v)
    (h : ∀ x : ℝ, 0 ≤ v*x^2 - 2*a*x + b) : a^2 ≤ v*b := by
  by_cases hv0 : v = 0
  · have ha : a = 0 := by
      by_contra hn
      have hh := h ((b+1)/(2*a))
      have hc : 2*a*((b+1)/(2*a)) = b+1 := by
        field_simp
      rw [hv0, zero_mul, hc] at hh
      linarith
    simp [ha, hv0]
  · have hh := mul_nonneg hv (h (a/v))
    have hc : v*(v*(a/v)^2 - 2*a*(a/v) + b) = v*b-a^2 := by
      field_simp
      ring
    rw [hc] at hh
    linarith

/-- Cauchy--Schwarz for first/second moments of a nonnegative finite real measure.
The normalization uses its true (not automatically unit) mass. -/
theorem continuous_defect_hankel (w : Measure ℝ) [IsFiniteMeasure w]
    (h1 : Integrable (fun x : ℝ => x) w)
    (h2 : Integrable (fun x : ℝ => x^2) w) :
    (∫ x : ℝ, x ∂w)^2 ≤ (∫ _ : ℝ, (1:ℝ) ∂w)*(∫ x : ℝ, x^2 ∂w) := by
  apply quadratic_psd (integral_nonneg (fun _ => zero_le_one))
  intro t
  have hn : 0 ≤ ∫ x : ℝ, (x-t)^2 ∂w := integral_nonneg (fun x => sq_nonneg (x-t))
  have he : (fun x : ℝ => (x-t)^2) =
      fun x : ℝ => (t^2 * 1 - (2*t)*x) + x^2 := by
    funext x
    ring
  have hconst : Integrable (fun _ : ℝ => t^2*(1:ℝ)) w := integrable_const _
  have hlin : Integrable (fun x : ℝ => (2*t)*x) w := h1.const_mul _
  have hadd : Integrable (fun x : ℝ => t^2*1-(2*t)*x) w := hconst.sub hlin
  have hc2 : (∫ x : ℝ, (2*t)*x ∂w) = (2*t)*(∫ x : ℝ, x ∂w) :=
    integral_const_mul _ _
  rw [he, integral_add hadd h2, integral_sub hconst hlin, hc2] at hn
  -- Express the integral of a constant by the integral of the constant one.
  have hc : (∫ _ : ℝ, t^2 * (1:ℝ) ∂w) = t^2 * (∫ _ : ℝ, (1:ℝ) ∂w) :=
    integral_const_mul _ _
  rw [hc] at hn
  nlinarith

/-- In particular, if the mass and moments of the positive defect w are known,
the phase variance and its mean log drift obey the joint elliptical inequality. -/
theorem log_variance_ellipse (w : Measure ℝ) [IsFiniteMeasure w]
    {v a₁ a₂ c₂ : ℝ} (h1 : Integrable (fun x : ℝ => x) w)
    (h2 : Integrable (fun x : ℝ => x^2) w)
    (hm : (∫ _ : ℝ, (1:ℝ) ∂w) = v)
    (hf : (∫ x : ℝ, x ∂w) = -a₁)
    (hs : (∫ x : ℝ, x^2 ∂w) = c₂*v-a₂) :
    a₁^2 ≤ v*(c₂*v-a₂) := by
  have h := continuous_defect_hankel w h1 h2
  rw [hm,hf,hs,neg_sq] at h
  exact h

/-- Every Hankel matrix of the true moments of an arbitrary positive real measure is
positive, not only the two-by-two matrix or atomic finite cases. -/
theorem continuous_all_order_hankel {n : ℕ} (w : Measure ℝ)
    (hm : ∀ l : ℕ, Integrable (fun x : ℝ => x^l) w) (b : Fin n → ℝ) :
    0 ≤ ∑ j : Fin n, ∑ k : Fin n,
      b j * b k * (∫ x : ℝ, x^(j.val+k.val) ∂w) := by
  classical
  let f (j k : Fin n) (x : ℝ) := b j * b k * x^(j.val+k.val)
  have hi (j k : Fin n) : Integrable (f j k) w := (hm _).const_mul _
  have hrow (j : Fin n) : Integrable (fun x : ℝ => ∑ k : Fin n, f j k x) w :=
    integrable_finsetSum _ (fun k _ => hi j k)
  have he (x : ℝ) : ∑ j : Fin n, ∑ k : Fin n, f j k x =
      (∑ j : Fin n, b j * x^j.val)^2 := by
    simp only [f, pow_two, Finset.sum_mul, Finset.mul_sum, pow_add]
    apply Finset.sum_congr rfl
    intro j _
    apply Finset.sum_congr rfl
    intro k _
    ring
  have hn : 0 ≤ ∫ x : ℝ, ∑ j : Fin n, ∑ k : Fin n, f j k x ∂w :=
    integral_nonneg (fun x => (he x).symm ▸ sq_nonneg _)
  rw [integral_finsetSum Finset.univ (fun j _ => hrow j)] at hn
  have hs (j : Fin n) : (∫ x : ℝ, ∑ k : Fin n, f j k x ∂w) =
      ∑ k : Fin n, b j*b k*(∫ x : ℝ, x^(j.val+k.val) ∂w) := by
    rw [integral_finsetSum Finset.univ (fun k _ => hi j k)]
    apply Finset.sum_congr rfl
    intro k _
    exact integral_const_mul _ _
  simp_rw [hs] at hn
  exact hn

/-- Evaluation of a real finite Hankel quadratic on a positive atomic certificate. -/
theorem atomic_hankel {ι : Type*} [Fintype ι] {n : ℕ} (x w : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (b : Fin n → ℝ) :
    0 ≤ ∑ j : Fin n, ∑ k : Fin n,
      b j * b k * (∑ i : ι, w i * x i ^ (j.val+k.val)) := by
  classical
  have h : 0 ≤ ∑ i : ι, w i * (∑ j : Fin n, b j * x i ^ j.val)^2 :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg _))
  calc
    0 ≤ _ := h
    _ = ∑ j : Fin n, ∑ k : Fin n,
        ∑ i : ι, w i * ((b j * x i ^ j.val) * (b k * x i ^ k.val)) := by
      simp only [pow_two, Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro j _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro k _
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      simp only [Finset.mul_sum, pow_add]
      apply Finset.sum_congr rfl
      intro j _
      apply Finset.sum_congr rfl
      intro k _
      apply Finset.sum_congr rfl
      intro i _
      ring

/-- Low scaled reference exponential-series coefficients from tan z / z,
encoded directly from the quadratic power-series differential recursion. -/
theorem reference_coefficients :
    let b₀ : ℚ := 1
    let b₁ : ℚ := b₀*b₀/3
    let b₂ : ℚ := (b₀*b₁+b₁*b₀)/5
    let b₃ : ℚ := (b₀*b₂+b₁*b₁+b₂*b₀)/7
    (2*b₁ = 2/3) ∧ (24*b₂ = 16/5) ∧ (720*b₃ = 272/7) := by
  norm_num

/-- Scaled log t=±1 with material masses 39/200 each: the two degree-three
parity blocks are positive definite, but the explicit quartic witness gives negative
defect. All d-coefficients here are computed by the convolution formula. -/
theorem quartic_negative_control :
    let a : ℚ := 39/100
    let c₂ : ℚ := 2/3
    let c₄ : ℚ := 16/5
    let c₆ : ℚ := 272/7
    let c₈ : ℚ := 7936/9
    let d₀ := 1-a
    let d₂ := c₂*(1-a)-a
    let d₄ := c₄*(1-a)-6*c₂*a-a
    let d₆ := c₆*(1-a)-15*c₄*a-15*c₂*a-a
    let d₈ := c₈*(1-a)-28*c₆*a-70*c₄*a-28*c₂*a-a
    (0 < d₀ ∧ 0 < d₂ ∧ 0 < d₀*d₄-d₂^2 ∧ 0 < d₂*d₆-d₄^2) ∧
      (d₈-40*d₆+400*d₄ = -52793/6300 ∧ d₈-40*d₆+400*d₄ < 0) := by
  norm_num

end Bgs.GreenHankel
