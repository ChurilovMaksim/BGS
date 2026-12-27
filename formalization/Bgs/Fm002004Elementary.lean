import Mathlib

/-! Exact algebraic ingredients of FM-002/003/004. No assertion of an
analytic loop equation, conditional limit, or Gaussian asymptotic. -/
namespace Bgs.FmLegacy

theorem mixed_bessel_factor (l r : ℝ) :
    l*((1+2*r)*l-r)-l^3-2*(r-l)^2 = (2*r-l)*(l^2+l-r) := by ring

/-- The weighted Jensen inequality gives the upper quadratic bound. -/
theorem upper_quadratic (l r : ℝ) (h : l+3*(r-l) ≥ 2*l^2) :
    l^2+l ≤ 3*r/2 := by linarith

/-- The upper bound excludes l=2r at positive r; Bessel then gives the lower quadratic. -/
theorem lower_quadratic (l r : ℝ) (hr : 0 < r) (hl : 0 ≤ l)
    (hU : l^2+l ≤ 3*r/2)
    (hB : 0 ≤ l*((1+2*r)*l-r)-l^3-2*(r-l)^2) :
    r ≤ l^2+l := by
  have hlt : l < 2*r := by nlinarith [sq_nonneg l]
  rw [mixed_bessel_factor] at hB
  by_contra! hn
  have hneg : (2*r-l)*(l^2+l-r) < 0 := mul_neg_of_pos_of_neg (sub_pos.mpr hlt) (by linarith)
  linarith

/-- Normalized radial derivative of the positive barrier correction. -/
theorem barrier_radial_guard (y c : ℝ) (hy : 0 ≤ y) (hY : y ≤ 1/4)
    (hc : 0 ≤ c) : -(15/8)*c ≤ 6*c*y*(4-21*y) := by
  have hp : 0 ≤ (1/4-y)*(126*y+15/2) :=
    mul_nonneg (sub_nonneg.mpr hY) (by linarith)
  have h : -(15/8 : ℝ) ≤ 6*y*(4-21*y) := by nlinarith
  have H := mul_le_mul_of_nonneg_left h hc
  nlinarith only [H]

theorem barrier_k_guard (t c : ℝ) (ht : 0 ≤ t) (ht1 : t ≤ 1) (hc : 0 ≤ c) :
    8*c*t^2*(1+t) ≤ 16*c := by
  have ht2 : t^2 ≤ 1 := by nlinarith [mul_nonneg (sub_nonneg.mpr ht1) (show 0 ≤ 1+t by positivity)]
  have h1 := mul_le_mul ht2 (show 1+t ≤ 2 by linarith) (show 0 ≤ 1+t by positivity) (by norm_num : (0:ℝ) ≤ 1)
  have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ 8*c by positivity)
  nlinarith only [h2]

theorem barrier_polynomial_guard (t : ℝ) (ht : 0 ≤ t) (ht1 : t ≤ 1) :
    -2*t^7+2*t^6+10*t^5+6*t^4 ≤ 8*(1+t) := by
  have h2 : t^2 ≤ 1 := by nlinarith [mul_nonneg (sub_nonneg.mpr ht1) (show 0 ≤ 1+t by positivity)]
  have h4 : t^4 ≤ 1 := by nlinarith [mul_nonneg (sub_nonneg.mpr h2) (show 0 ≤ 1+t^2 by positivity)]
  have h6 : t^6 ≤ 1 := by
    have hh := mul_le_mul h4 h2 (sq_nonneg t) (by norm_num : (0:ℝ) ≤ 1)
    nlinarith only [hh]
  have h5 : t^5 ≤ t := by
    have hh := mul_le_mul_of_nonneg_right h4 ht
    nlinarith only [hh]
  have h := mul_le_mul_of_nonneg_right h6 (sub_nonneg.mpr ht1)
  nlinarith only [h, h4, h5]

theorem barrier_margin_square : (369/512 : ℚ)^2 > 9/32 := by norm_num

theorem frozen_variance_arithmetic : (66033/160000 : ℚ)-2*(7/2000000) = 1650797/4000000 := by norm_num

#print axioms mixed_bessel_factor
#print axioms upper_quadratic
#print axioms lower_quadratic
#print axioms barrier_radial_guard
#print axioms barrier_k_guard
#print axioms barrier_polynomial_guard
#print axioms barrier_margin_square
#print axioms frozen_variance_arithmetic
end Bgs.FmLegacy
