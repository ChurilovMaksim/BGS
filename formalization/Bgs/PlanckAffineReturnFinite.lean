import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic

/-! Finite mathematical kernels for positive-definite affine return dominance.
They do not formalize the periodized Gaussian Weyl identity or the entire physical proof. -/
namespace Bgs.PlanckAffineReturnFinite
open scoped BigOperators

/-- All surviving Fourier coefficients are nonnegative; adding any coset's phase cannot amplify their sum. -/
theorem coset_phase_cap {ι : Type*} (s : Finset ι) (a : ι → ℝ) (u : ι → ℂ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hu : ∀ i ∈ s, ‖u i‖ ≤ 1) :
    ‖∑ i ∈ s, (a i : ℂ) * u i‖ ≤ ∑ i ∈ s, a i := by
  calc
    ‖∑ i ∈ s, (a i : ℂ) * u i‖ ≤ ∑ i ∈ s, ‖(a i : ℂ) * u i‖ := norm_sum_le _ _
    _ ≤ _ := Finset.sum_le_sum fun i hi => by
      rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (ha i hi)]
      simpa using mul_le_mul_of_nonneg_left (hu i hi) (ha i hi)

/-- A finite family of affine trace contributions uses the sum of absolute coefficients, not signed cancellation. -/
theorem affine_wiener_majorant {ι : Type*} (s : Finset ι) (c w : ι → ℂ) (B : ℝ)
    (hw : ∀ i ∈ s, ‖w i‖ ≤ B) :
    ‖∑ i ∈ s, c i * w i‖ ≤ (∑ i ∈ s, ‖c i‖) * B := by
  rw [Finset.sum_mul]
  calc
    ‖∑ i ∈ s, c i * w i‖ ≤ ∑ i ∈ s, ‖c i * w i‖ := norm_sum_le _ _
    _ ≤ _ := Finset.sum_le_sum fun i hi => by
      rw [norm_mul]
      exact mul_le_mul_of_nonneg_left (hw i hi) (norm_nonneg _)

/-- The zero clock is not multiplied by the perturbation budget in the positive Fejer sum. -/
theorem preserve_zero_clock {ι : Type*} (s : Finset ι) (w b c : ι → ℝ) (q K : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hc : ∀ i ∈ s, c i ≤ K*b i) :
    q + ∑ i ∈ s, w i * c i ≤ q + K * (∑ i ∈ s, w i * b i) := by
  suffices hh : (∑ i ∈ s, w i * c i) ≤ K * (∑ i ∈ s, w i * b i) by linarith
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  calc
    w i * c i ≤ w i * (K * b i) := mul_le_mul_of_nonneg_left (hc i hi) (hw i hi)
    _ = K * (w i*b i) := by ring

/-- Birth-depth layer decomposition for a single nonzero Weyl frequency; no division is used. -/
theorem valuation_layers (q j : ℕ) (hq : 1 ≤ q) :
    1 + (q-1) * (∑ k ∈ Finset.range j, q^k) = q^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ← Nat.add_assoc, ih, pow_succ]
    have h : q-1+1=q := by omega
    calc q^j+(q-1)*q^j = q^j*(q-1+1) := by ring
         _ = q^j*q := by rw [h]

/-- End-level direct numerical implication using certified outward rational approximants. -/
theorem last_level_guard (q e d cinv : ℚ) (hq : q=41/5)
    (he : e≤3402/1000) (he0 : 0≤e) (hd : d≤8901/1000)
    (hc : cinv≤1001/1000) (hc0 : 0≤cinv) :
    cinv * (q+e*(d-q)) < 107/10 := by
  subst q
  have h1 : e*(d-41/5) ≤ e*(8901/1000-41/5) :=
    mul_le_mul_of_nonneg_left (by linarith) he0
  have h2 : e*(8901/1000-41/5) ≤ (3402/1000)*(8901/1000-41/5) :=
    mul_le_mul_of_nonneg_right he (by norm_num)
  have h3 : 41/5+e*(d-41/5) ≤ (41/5+(3402/1000)*(8901/1000-41/5) : ℚ) := by linarith
  calc cinv * (41/5+e*(d-41/5)) ≤ cinv*(41/5+(3402/1000)*(8901/1000-41/5)) :=
          mul_le_mul_of_nonneg_left h3 hc0
       _ ≤ (1001/1000)*(41/5+(3402/1000)*(8901/1000-41/5)) :=
          mul_le_mul_of_nonneg_right hc (by norm_num)
       _ < 107/10 := by norm_num

end Bgs.PlanckAffineReturnFinite
