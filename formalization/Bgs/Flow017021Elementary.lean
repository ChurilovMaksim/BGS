import Mathlib.Tactic

/-! Elementary arithmetic constituents of historical FLOW-017–021.
No stochastic law, determinant kernel, Haar integration, packet estimate,
or analytic heat-semigroup statement is formalized here. -/
namespace Bgs.Flow017021Elementary

/-- FLOW-020 G13 near-one quadratic certificate. -/
theorem wick_floor (x : ℝ) (hx : 0 ≤ x) :
    (1-x)^2+(1-2*x+x^2/2)^2 ≥ 1/32 := by
  by_cases hl : x ≤ 3/4
  · nlinarith [sq_nonneg (1-2*x+x^2/2), mul_nonneg
        (show 0 ≤ 3/4-x by linarith) (show 0 ≤ 5/4-x by linarith)]
  by_cases hr : 5/4 ≤ x
  · nlinarith [sq_nonneg (1-2*x+x^2/2), mul_nonneg
        (show 0 ≤ x-5/4 by linarith) (show 0 ≤ x-3/4 by linarith)]
  · have hp : 1-2*x+x^2/2 ≤ -7/32 := by
      nlinarith [mul_nonneg (show 0 ≤ x-3/4 by linarith)
                            (show 0 ≤ 13/4-x by linarith)]
    nlinarith [sq_nonneg (1-x), mul_nonneg (show 0 ≤ -(1-2*x+x^2/2)-7/32 by linarith)
                                           (show 0 ≤ -(1-2*x+x^2/2)+7/32 by linarith)]

/-- FLOW-021 H27 first squared coefficient exponent. -/
theorem first_exponent (N t x : ℝ) :
    -t*(N*x+N*x^2-x)+N*t*x/2+3*N*x*t*x/2
      = -N*t*x*(1-x)/2+t*x := by ring

/-- FLOW-021 H27 contracted coefficient exponent. -/
theorem contracted_exponent (N t x k : ℝ) :
    -t*(N*x+N*x^2-x)+N*t*x/2+3*k*t*x/2+t*x*(N*x-k-1)
      = -t*x*(N-k)/2 := by ring

/-- FLOW-020 G15 scaled minimum rate on a stable band. -/
theorem stable_band (x a b : ℝ) (ha : 0 ≤ a) (hax : a ≤ x)
    (hxb : x ≤ b) (hb : b ≤ 1) :
    a*(1-b) ≤ x*(1-x) := by
  calc a*(1-b) ≤ x*(1-b) := mul_le_mul_of_nonneg_right hax (sub_nonneg.mpr hb)
    _ ≤ x*(1-x) := mul_le_mul_of_nonneg_left (by linarith) (ha.trans hax)

end Bgs.Flow017021Elementary
