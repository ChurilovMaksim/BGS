import Mathlib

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
