import Mathlib
/-! Real algebra backing the multihole moment bound. No representation
theory or stochastic process is formalized here. -/
namespace MultiHoleRateFinite

theorem fourth_increment (e h r d : ℝ)
    (hinc : 0 ≤ e^2-h^2) (he : e^2 ≤ r^2+d) (hh : h^2 ≤ r^2) :
    e^4-h^4 ≤ (2*r^2+d)*(e^2-h^2) := by
  nlinarith [mul_nonneg hinc (show 0 ≤ 2*r^2+d-e^2-h^2 by linarith)]

theorem global_moment (d q k r v m : ℝ)
    (hd : 0 ≤ d) (hq : 0 < q) (hk : 0 < k)
    (h1 : q^2 ≤ k) (h2 : 4*r^2*q ≤ k)
    (hv : v = d/q)
    (hm : m ≤ (9*d^2+12*r^2*d)/k) :
    m ≤ 9*v^2+3*v := by
  have hv0 : 0 ≤ v := by rw [hv]; positivity
  have hdq : d = v*q := by rw [hv]; field_simp
  have hsq : 0 ≤ v^2 := sq_nonneg v
  apply le_trans hm
  apply (div_le_iff₀ hk).2
  rw [hdq]
  nlinarith [mul_nonneg hsq (sub_nonneg.mpr h1),
    mul_nonneg hv0 (sub_nonneg.mpr h2)]

theorem bernstein_lower (v : ℝ) (hv : 0 ≤ v) :
    3+9*v ≤ 9*(1+v) := by linarith

#print axioms fourth_increment
#print axioms global_moment
#print axioms bernstein_lower
end MultiHoleRateFinite
