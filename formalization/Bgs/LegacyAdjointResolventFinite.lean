import Mathlib

/-! Finite scalar constituent identities for the exact adjoint-resolvent
representation. These are not formalizations of the unitary spectral
theorem, the hyperbolic expansions, or the BGS limit. -/
namespace Bgs.LegacyAdjointResolvent

theorem rationalPoissonDenominator (n q x : ℝ) (hq : q ≠ 0) :
    n^2/2*(1-x) + n^2*(1-q)^2/(4*q) =
      n^2/(4*q)*(1-2*q*x+q^2) := by
  field_simp [hq] <;> ring

theorem positivePoissonDenominator (q x : ℝ)
    (hq : 0 < q) (hq1 : q < 1) (hx : x ≤ 1) :
    0 < 1-2*q*x+q^2 := by
  have h0 : 0 < 1-q := sub_pos.mpr hq1
  have h1 : 0 < (1-q)^2 := by positivity
  have h2 : 0 ≤ 2*q*(1-x) := mul_nonneg (by positivity) (sub_nonneg.mpr hx)
  nlinarith

theorem normalizedKernelBounds (c v z : ℝ) (hv : 0 ≤ v)
    (hz : 0 ≤ z) (hz1 : z ≤ 1) (hc : 1+v ≤ c) :
    1 ≤ c/(1+v*z) ∧ c/(1+v*z) ≤ c := by
  have h : 0 ≤ v*z := mul_nonneg hv hz
  have hd : 0 < 1+v*z := by linarith
  have hc0 : 0 ≤ c := by linarith
  have hvz : v*z ≤ v := by simpa using mul_le_mul_of_nonneg_left hz1 hv
  constructor
  · apply (le_div_iff₀ hd).2
    linarith
  · apply (div_le_iff₀ hd).2
    nlinarith [mul_nonneg hc0 h]

theorem sharpLeadingCoefficientBound (z : ℝ) (hz : 0 ≤ z)
    (hz1 : z ≤ 1) : 0 ≤ 2*z-z^2 ∧ 2*z-z^2 ≤ 1 := by
  constructor
  · nlinarith [mul_nonneg hz (show 0 ≤ 2-z by linarith)]
  · nlinarith [sq_nonneg (1-z)]

#print axioms rationalPoissonDenominator
#print axioms positivePoissonDenominator
#print axioms normalizedKernelBounds
#print axioms sharpLeadingCoefficientBound
end Bgs.LegacyAdjointResolvent
