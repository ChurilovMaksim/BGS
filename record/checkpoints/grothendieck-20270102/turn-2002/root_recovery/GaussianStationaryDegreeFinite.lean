import Mathlib

/- Bounded arithmetic component only, not the analytic stationary theorem. -/
namespace GaussianStationaryDegreeFinite

theorem cubic_degree_gain (q k : ℚ) (h : 3 * q ≤ k) :
    q - k / 2 ≤ -k / 6 := by
  linarith

theorem centered_quadratic_damping (L E u c : ℚ)
    (hu : 0 ≤ u) (hc : 0 ≤ c) (h : E ≤ c * L / 2) :
    -c * L * u + E * u ≤ -(c * L / 2) * u := by
  have hm := mul_le_mul_of_nonneg_right h hu
  linarith

end GaussianStationaryDegreeFinite
