import Mathlib

/-! Rational sublemmas for the selected two-short-link section. This file
    does not formalize hyperbolic shadowing, coarea, or spectral limits. -/
namespace Bgs.NativeShortLinkSectionGuard

private def wedge (u v : ℚ × ℚ) : ℚ := u.1 * v.2 - u.2 * v.1

theorem ribbonFourJumps (x y v t a b : ℚ) :
    -(wedge (0, t-b*y) (-v,-t) + wedge (a*v,y) (-x,-y) +
      wedge (0,a*y-t) (v,t) + wedge (-b*v,-y) (x,y))/2 =
      -x*y-v*t+(a+b)*v*y := by
  unfold wedge
  ring

theorem oneStepAnnularMargin (d : ℚ) (hd : 0 < d) :
    12*d/5 < 5*(3*d/5) := by linarith

theorem hardWindowNondegenerate (d x v h : ℚ) (hd : 0 < d)
    (hx : d ≤ x) (hv : v ≤ 2*d) (hh₀ : 0 ≤ h) (hh₁ : h ≤ 2/5) :
    d/5 ≤ x - h*v := by
  have h₁ : h*v ≤ h*(2*d) := mul_le_mul_of_nonneg_left hv hh₀
  have h₂ : h*(2*d) ≤ (2/5)*(2*d) :=
    mul_le_mul_of_nonneg_right hh₁ (by linarith)
  linarith

theorem coareaExponentMargin :
    (1 : ℚ) + 2*(-49/100) + (-49/100 + 2/20)/4 + 1/25 < -3/100 := by
  norm_num

theorem boundaryExponent : (2 : ℚ)/100 - 1/20 = -3/100 := by norm_num

end Bgs.NativeShortLinkSectionGuard
