import Mathlib.Tactic

/-! Elementary algebra used by historical BGS-FLOW-001–004.
No claims about stochastic existence, matrix spectral flow, GUE Wick,
eigenphase covariance, Dyson transfer, or asymptotic limits are certified.
-/
namespace Bgs.Flow001004Elementary

/-- FLOW-004 residual covariance inequality for a scalar square root.
Use s = sqrt λ, b = 1/sqrt N in the matrix spectral theorem. -/
theorem root_residual (s b : ℝ) (hs : 0 ≤ s) (hb : 0 ≤ b) :
    b^2*(s-b)^2 ≤ (s^2-b^2)^2 := by
  have h : 0 ≤ s*(s+2*b)*(s-b)^2 := by positivity
  calc b^2*(s-b)^2 ≤ b^2*(s-b)^2+s*(s+2*b)*(s-b)^2 := by linarith
  _ = (s^2-b^2)^2 := by ring

/-- FLOW-004 first low harmonic drift, after the scalar triangle estimate. -/
theorem first_harmonic_energy (a b : ℝ) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) :
    -a^2 + b*a^2/2 + b^2*a^2/2 ≤ 0 := by
  have h : 0 ≤ a^2*(1-b)*(2+b) :=
    mul_nonneg (mul_nonneg (sq_nonneg a) (sub_nonneg.mpr hb1)) (by linarith)
  nlinarith

/-- FLOW-004 second low harmonic drift bound; a,b,c are absolute values
of the first three normalized traces. -/
theorem second_harmonic_energy (a b c : ℝ)
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hb0 : 0 ≤ b) (hb1 : b ≤ 1)
    (hc0 : 0 ≤ c) (hc1 : c ≤ 1) :
    -b^2 + 2*b*a^2 + b^2*a^2 + b^2*a*c + b^4 ≤ 3*a^2+b^2 := by
  have h1 : b*a^2 ≤ a^2 := by nlinarith [mul_nonneg (sq_nonneg a) (sub_nonneg.mpr hb1)]
  have hb2 : b^2 ≤ 1 := by nlinarith [mul_nonneg hb0 (sub_nonneg.mpr hb1)]
  have h2 : b^2*a^2 ≤ a^2 := by nlinarith [mul_nonneg (sq_nonneg a) (sub_nonneg.mpr hb2)]
  have hac : a*c ≤ 1 := by
    exact (mul_le_mul_of_nonneg_left hc1 ha0).trans (by simpa using ha1)
  have h3 : b^2*a*c ≤ b^2 := by
    calc b^2*a*c = b^2*(a*c) := by ring
      _ ≤ b^2*1 := mul_le_mul_of_nonneg_left hac (sq_nonneg b)
      _ = b^2 := by ring
  have h4 : b^4 ≤ b^2 := by nlinarith [mul_nonneg (sq_nonneg b) (sub_nonneg.mpr hb2)]
  linarith

/-- FLOW-003 exact finite Haar-moment arithmetic once the moments have been
obtained by character orthogonality (not formalized here). -/
theorem haar_defect_arithmetic (N : ℝ) (hn : N ≠ 0) :
    6 - 2 + (2+8-8*2+2*4)/(N^2) = 4 + 2/N^2 := by ring

/-- FLOW-004 stopping-exponent coefficient. -/
theorem stopping_coefficient (K t : ℝ) (ht : t ≠ 0) :
    (K^2/32)/(24*t) = K^2/(768*t) := by field_simp <;> ring

end Bgs.Flow001004Elementary
