import Mathlib
/-! Scalar finite inequalities for the crossed quantum information argument.
No coherent-frame, Gibbs, Holevo or native asymptotic theorem is formalized. -/
namespace CrossedEntropyFinite

theorem rank_cancel (r e : ℝ) (hr : 0 < r) :
    (Real.sqrt r * e)^2 / r = e^2 := by
  rw [mul_pow, Real.sq_sqrt (le_of_lt hr)]
  field_simp [ne_of_gt hr]

theorem information_floor (Hjoint Hsum Hcond gamma m err : ℝ)
    (hdef : Hsum-Hjoint ≤ m*gamma/4+err)
    (hmi : m*gamma ≤ Hsum-Hcond) :
    3*m*gamma/4-err ≤ Hjoint-Hcond := by linarith

theorem max_eigen_purity {ι : Type} (s : Finset ι) (p : ι → ℝ)
    (c : ℝ) (hp : ∀ i ∈ s, 0 ≤ p i)
    (hc : ∀ i ∈ s, p i ≤ c) (hm : ∑ i ∈ s, p i = 1) :
    ∑ i ∈ s, (p i)^2 ≤ c := by
  calc
    ∑ i ∈ s, (p i)^2 ≤ ∑ i ∈ s, c*p i := by
      exact Finset.sum_le_sum (fun i hi => by nlinarith [mul_nonneg (hp i hi) (sub_nonneg.mpr (hc i hi))])
    _ = c := by rw [← Finset.mul_sum, hm, mul_one]

theorem leakage_scaled (g r d eta : ℝ) (hg : 0 < g) (hr : 0 < r)
    (hdelta : 0 ≤ d) (h : eta ≤ Real.sqrt r*d/g) :
    eta*g ≤ Real.sqrt r*d := by
  exact (le_div_iff₀ hg).mp h

theorem product_modulus (a b z : ℂ) (ha : ‖a‖ = ‖b‖)
    (hb : b ≠ 0) (h : a = z*b) : ‖z‖ = 1 := by
  have hb' : 0 < ‖b‖ := norm_pos_iff.mpr hb
  rw [h, norm_mul] at ha
  nlinarith

#print axioms rank_cancel
#print axioms information_floor
#print axioms max_eigen_purity
#print axioms leakage_scaled
#print axioms product_modulus
end CrossedEntropyFinite
