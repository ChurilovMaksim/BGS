module
public import Mathlib
@[expose] public section

/-! Finite recurrence and one-visit algebra for RES-001 and RES-005.
No Fourier estimates, spectral convergence, or analytic orbit theorem
are formalized here. This file requires compilation before being cited. -/
namespace Bgs.Mathlib.ResonanceAudit

/-- The Casoratian is unchanged under one recurrence step. -/
theorem recurrence_cassini (T b c : ℤ) :
    (T * c - b) ^ 2 - c * (T * (T * c - b) - c) =
      c ^ 2 - b * (T * c - b) := by ring

/-- Its value for the initial pair (1,T+1). -/
theorem recurrence_cassini_initial (T : ℤ) :
    (T + 1)^2 - (T * (T + 1) - 1) = T + 2 := by ring

/-- The summand identity behind the exact telescoping formula. -/
theorem recurrence_reciprocal_step (a b c : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) :
    b / a - c / b = (b^2 - a*c)/(a*b) := by
  field_simp
  <;> ring

/-- Consecutive difference of the invariant expressed in expanding and
contracting eigen-coordinates. No claim is made here that the coordinates
come from a particular lattice. -/
theorem invariant_difference (D E L x : ℝ)
    (hD : D ≠ 0) (hL : L ≠ 0) (hx : x ≠ 0) :
    (D * (L*x) + E / (L*x)) - (D*x + E/x) =
      D*x*(L-1)*(1 - (E/D)/(L*x^2)) := by
  field_simp
  <;> ring

/-- On the certified cone, the square bracket is positive for every
positive lag since x=L^r is at least L. -/
theorem monotone_bracket_pos (L x R : ℝ)
    (hL : 1 < L) (hx : L ≤ x) (hR : R ≤ L^2) :
    0 < 1 - R/(L*x^2) := by
  have hLp : 0 < L := by linarith
  have hxp : 0 < x := lt_of_lt_of_le hLp hx
  have hs : L^2 ≤ x^2 := by
    have hprod := mul_nonneg (sub_nonneg.mpr hx) (add_nonneg hxp.le hLp.le)
    nlinarith
  have hd : 0 < L*x^2 := by positivity
  have hStrict : x^2 < L*x^2 := by
    have hh := mul_pos (sub_pos.mpr hL) (show 0 < x^2 by positivity)
    nlinarith
  have hh : R/(L*x^2) < 1 := (div_lt_one hd).2 (lt_of_le_of_lt (hR.trans hs) hStrict)
  linarith

/-- Published conservative rational perturbation margin in RES-005.
These constants need the separately checked Fourier moments. -/
theorem central_perturbation_bound :
    (103/100 : ℚ)*(177/250)*((63/5)*(101/100)+(101/100)^2) < 401/40 := by norm_num

theorem central_lower_margin : (68/5 : ℚ) - 401/40 = 143/40 := by norm_num
theorem neighborhood_margin : (7/2 : ℚ) - 10401/5000 > 1 := by norm_num

#print axioms recurrence_cassini
#print axioms recurrence_cassini_initial
#print axioms recurrence_reciprocal_step
#print axioms invariant_difference
#print axioms monotone_bracket_pos
#print axioms central_perturbation_bound
end Bgs.Mathlib.ResonanceAudit
