import Mathlib


/- Bounded algebraic scope: exact two-direction Laurent contact identity,
   including one finite geometric-polynomial factor. Not the analytic theorem. -/
namespace LocalizedContactFilterFinite

theorem exact_contact_base (z₁ z₂ w₁ w₂ : ℚ)
    (h₁ : z₁ * w₁ = 1) (h₂ : z₂ * w₂ = 1) :
    let c := (1 / 2 : ℚ) + (z₁ + w₁ + z₂ + w₂) / 8
    1 - c = ((z₁ - 1) * (w₁ - 1) + (z₂ - 1) * (w₂ - 1)) / 8 := by
  dsimp
  linear_combination -(1/8 : ℚ) * h₁ - (1/8 : ℚ) * h₂

theorem geometric_factor (c : ℚ) (L : ℕ) :
    (1 - c) * (∑ r ∈ Finset.range L, c ^ r) = 1 - c ^ L := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
    ring

theorem exact_contact_power (z₁ z₂ w₁ w₂ : ℚ) (L : ℕ)
    (h₁ : z₁ * w₁ = 1) (h₂ : z₂ * w₂ = 1) :
    let c := (1 / 2 : ℚ) + (z₁ + w₁ + z₂ + w₂) / 8
    1 - c ^ L =
      (z₁ - 1) * ((w₁ - 1) / 8 * (∑ r ∈ Finset.range L, c ^ r)) +
      (z₂ - 1) * ((w₂ - 1) / 8 * (∑ r ∈ Finset.range L, c ^ r)) := by
  dsimp
  rw [← geometric_factor]
  rw [exact_contact_base z₁ z₂ w₁ w₂ h₁ h₂]
  ring

end LocalizedContactFilterFinite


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


/- Bounded exact algebra identity for one finite divergence step; no analytic
   stationary-phase or formal infinite-series assertion in this module. -/
namespace StationaryWardFinite

theorem one_step_decomposition (c cr b r chi : ℚ)
    (hr : c * (1 - chi) * r = (cr - c) * b * r) :
    c * r = c * chi * r + cr * b * r - c * b * r := by
  nlinarith only [hr]

theorem artificial_order (lambda a p : ℚ) (J : ℕ) :
    lambda * (lambda ^ J * a) * p = lambda ^ (J + 1) * (a * p) := by
  rw [pow_succ]
  ring

end StationaryWardFinite

#print axioms LocalizedContactFilterFinite.exact_contact_base
#print axioms LocalizedContactFilterFinite.geometric_factor
#print axioms LocalizedContactFilterFinite.exact_contact_power
#print axioms GaussianStationaryDegreeFinite.cubic_degree_gain
#print axioms GaussianStationaryDegreeFinite.centered_quadratic_damping
#print axioms StationaryWardFinite.one_step_decomposition
#print axioms StationaryWardFinite.artificial_order
