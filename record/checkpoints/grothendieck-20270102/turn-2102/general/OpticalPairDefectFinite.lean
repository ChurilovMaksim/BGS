import Mathlib

/-!
Bounded polynomial identities underlying the two-label optical defect.
This file does not formalize the analytic Dirichlet integral, Hardy limit,
Gaussian coupling, or native spectral conclusion.
-/
namespace OpticalPairDefectFinite

theorem weighted_variance_two (a b x y : ℝ) :
    (a + b) * (a * x^2 + b * y^2) - (a*x + b*y)^2 =
      a*b*(x-y)^2 := by
  ring

theorem weighted_variance_two_re_im (a b xr xi yr yi : ℝ) :
    (a+b) * (a*(xr^2+xi^2)+b*(yr^2+yi^2)) -
      ((a*xr+b*yr)^2+(a*xi+b*yi)^2) =
      a*b*((xr-yr)^2+(xi-yi)^2) := by
  ring

theorem mobius_cross {R : Type*} [CommRing R] (z w r s : R) :
    (z-r)*(1-s*w)-(w-r)*(1-s*z) =
      (1-r*s)*(z-w) := by
  ring

theorem radial_denominator_cleared (r rho y x : ℝ)
    (h : rho*(1+r^2+y*(1-r^2)) = r*(1+rho^2)) :
    rho*(1+r^2-2*r*x+y*(1-r^2)) =
      r*(1+rho^2-2*rho*x) := by
  linear_combination h

theorem weighted_variance_three (a b c x y z : ℝ) :
    (a+b+c)*(a*x^2+b*y^2+c*z^2)-(a*x+b*y+c*z)^2 =
      a*b*(x-y)^2+a*c*(x-z)^2+b*c*(y-z)^2 := by
  ring

#print axioms weighted_variance_two
#print axioms weighted_variance_two_re_im
#print axioms mobius_cross
#print axioms radial_denominator_cleared
#print axioms weighted_variance_three

end OpticalPairDefectFinite
