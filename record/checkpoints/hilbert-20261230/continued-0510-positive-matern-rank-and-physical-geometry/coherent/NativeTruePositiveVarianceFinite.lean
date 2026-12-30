import Lean

/-! Rational finite certificates for the physical variance identity. The
continuous integration, strip estimates and transcendence argument are in the proof text. -/
namespace Bgs.NativeTruePositiveVarianceFinite

theorem cancelled_opposite_shores (a r d : Rat) :
   1+a*(r+d)-(1+a*r)*(1+a*d) = -(a*a*r*d) := by grind

def primitiveFactor (a r d t : Rat) :=
  2*a*a*(r-t)*(d-t)+a*(r+d-2*t)+1

theorem primitive_exact_derivative (a r d t : Rat) :
    2*a*primitiveFactor a r d t-2*a*a*((r-t)+(d-t))-2*a =
      4*a*a*a*(r-t)*(d-t) := by unfold primitiveFactor; grind

theorem primitive_lower_endpoint (a r d : Rat) :
    primitiveFactor a r d 0=(1+a*r)*(1+a*d)+a*a*r*d := by
  unfold primitiveFactor; grind

theorem primitive_upper_endpoint (a r d : Rat) :
    primitiveFactor a r d r=1+a*(d-r) := by unfold primitiveFactor; grind

theorem centered_second_moment (m q f : Rat) :
    q-m*m=(q-2*f*m+f*f)-(m-f)*(m-f) := by grind

theorem mixed_cubic_cancels (u v : Rat) :
    ((u+v)*(u+v)+(-u+v)*(-u+v))/2-u*u=v*v := by grind

private theorem sq_nonneg (x : Rat) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Rat.mul_nonneg h h
  · have hn : 0≤ -x := by grind
    have t:=Rat.mul_nonneg hn hn
    grind

theorem poincare_kernel_amgm (u v : Rat) : 2*u*v≤u*u+v*v := by
  have g : 0≤(u-v)*(u-v) := sq_nonneg _
  grind

theorem damping_highest_polynomial (z y b : Rat) :
  (1+2*b)*2*(z*z-y*y)-(1+b)*(1+b)*(2*z)*(2*z)=
  -2*(z*z+y*y)*(1+2*b)-4*b*b*z*z := by grind

theorem damping_highest_strictly_negative (z y b : Rat)
    (hz : 0<z*z+y*y) (hb : 0≤b) :
    -2*(z*z+y*y)*(1+2*b)-4*b*b*z*z<0 := by
  have t := Rat.mul_pos hz (show 0<1+2*b by grind)
  have t' : 0≤(b*z)*(b*z) := sq_nonneg _
  grind

theorem two_shore_gain (a x y : Rat) :
   4*a*a*a*(x*x+y*y)+4*a*a*a*(x*x+(-y)*(-y)) =
     8*a*a*a*(x*x+y*y) := by grind

theorem no_hidden_rankone_zero (p q : Rat) (hp : 0≤p) (hq : 0≤q) :
    p+q=0 ↔ p=0 ∧ q=0 := by grind

theorem extreme_jacobian_scale (a u : Rat) (ha : 0<a) (hu : 0<u) :
  0<2*u*u*(1+a*u)*(1+2*a*u) := by
  have t:=Rat.mul_pos ha hu
  have t₂:=Rat.mul_pos hu hu
  have p := Rat.mul_pos t₂ (show 0<1+a*u by grind)
  have q := Rat.mul_pos p (show 0<1+2*a*u by grind)
  grind

end Bgs.NativeTruePositiveVarianceFinite
#print axioms Bgs.NativeTruePositiveVarianceFinite.cancelled_opposite_shores
#print axioms Bgs.NativeTruePositiveVarianceFinite.primitive_exact_derivative
#print axioms Bgs.NativeTruePositiveVarianceFinite.primitive_lower_endpoint
#print axioms Bgs.NativeTruePositiveVarianceFinite.primitive_upper_endpoint
#print axioms Bgs.NativeTruePositiveVarianceFinite.centered_second_moment
#print axioms Bgs.NativeTruePositiveVarianceFinite.mixed_cubic_cancels
#print axioms Bgs.NativeTruePositiveVarianceFinite.poincare_kernel_amgm
#print axioms Bgs.NativeTruePositiveVarianceFinite.damping_highest_polynomial
#print axioms Bgs.NativeTruePositiveVarianceFinite.damping_highest_strictly_negative
#print axioms Bgs.NativeTruePositiveVarianceFinite.two_shore_gain
#print axioms Bgs.NativeTruePositiveVarianceFinite.no_hidden_rankone_zero
#print axioms Bgs.NativeTruePositiveVarianceFinite.extreme_jacobian_scale
