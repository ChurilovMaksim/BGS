import Mathlib
/-! Scalar finite algebra for the circular Green phase characterizations.
The analytic disc, Jensen measures, and DLR limits are not formalized. -/
namespace Bgs.CircularGreenPhaseFinite
theorem phase_variance_budget (mass variance logMoment : ℝ)
    (h : mass*variance+logMoment ≤ variance) :
    logMoment ≤ (1-mass)*variance := by nlinarith
theorem tangent_void_budget (v c e q : ℝ) (hv : 0 ≤ v) (hc : 0 ≤ c)
    (he : c*v ≤ e) (hq : e ≤ q) : c*v ≤ q := le_trans he hq
theorem material_mean_budget (mass : ℝ) (hm : mass ≤ 1) :
    0 ≤ 1-mass := by linarith
theorem harmonic_split_mass (m v : ℝ) (h : v=1-m) : m+v=1 := by linarith
theorem log_stability_rate (v m C : ℝ) (h : |m| ≤ v) (hC : 0 ≤ C) :
    |C*m| ≤ C*v := by rw [abs_mul,abs_of_nonneg hC]; exact mul_le_mul_of_nonneg_left h hC
theorem correction_preserves_total (n a b : ℝ) (h : a+b=0) :
    n*a+n*b=0 := by rw [←mul_add,h,mul_zero]
#print axioms phase_variance_budget
#print axioms tangent_void_budget
#print axioms material_mean_budget
#print axioms harmonic_split_mass
#print axioms log_stability_rate
#print axioms correction_preserves_total
end Bgs.CircularGreenPhaseFinite
