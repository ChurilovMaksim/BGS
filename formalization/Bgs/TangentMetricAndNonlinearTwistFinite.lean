import Lean
/- Exact finite polynomial identities used in the dual-covariance metric transform and
   the actual chirp's rectangular second difference (not a formalization of limits). -/
namespace Bgs.TangentMetricAndNonlinearTwistFinite

def g11 (c d x y z : Int) := d^2*x-2*c*d*y+c^2*z
def g12 (a b c d x y z : Int) := -b*d*x+(a*d+b*c)*y-a*c*z
def g22 (a b x y z : Int) := b^2*x-2*a*b*y+a^2*z

theorem dual_outer_quadratic (c d u v : Int) :
 (d*u-c*v)^2=g11 c d (u^2) (u*v) (v^2) := by unfold g11; grind
theorem dual_outer_mixed (a b c d u v : Int) :
 (d*u-c*v)*(-b*u+a*v)=g12 a b c d (u^2) (u*v) (v^2) := by unfold g12; grind
theorem dual_outer_second (a b u v : Int) :
 (-b*u+a*v)^2=g22 a b (u^2) (u*v) (v^2) := by unfold g22; grind

theorem metric_pull_x (a b c d x y z : Int) :
 a^2*g11 c d x y z+2*a*c*g12 a b c d x y z+c^2*g22 a b x y z
   =(a*d-b*c)^2*x := by unfold g11 g12 g22; grind
theorem metric_pull_cross (a b c d x y z : Int) :
 a*b*g11 c d x y z+(a*d+b*c)*g12 a b c d x y z+c*d*g22 a b x y z
   =(a*d-b*c)^2*y := by unfold g11 g12 g22; grind
theorem metric_pull_y (a b c d x y z : Int) :
 b^2*g11 c d x y z+2*b*d*g12 a b c d x y z+d^2*g22 a b x y z
   =(a*d-b*c)^2*z := by unfold g11 g12 g22; grind
theorem scalar_determinant_orbit (a b c d x y z : Int) :
 g11 c d x y z * g22 a b x y z - (g12 a b c d x y z)^2
    =(a*d-b*c)^2*(x*z-y^2) := by unfold g11 g12 g22; grind
theorem unimodular_metric_ellipsoid (a b c d x y z u v : Int) (h:a*d-b*c=1) :
  g11 c d x y z*(a*u+b*v)^2+2*g12 a b c d x y z*(a*u+b*v)*(c*u+d*v)
    +g22 a b x y z*(c*u+d*v)^2 = x*u^2+2*y*u*v+z*v^2 := by
   have q : g11 c d x y z*(a*u+b*v)^2+2*g12 a b c d x y z*(a*u+b*v)*(c*u+d*v)
       +g22 a b x y z*(c*u+d*v)^2 = (a*d-b*c)^2*(x*u^2+2*y*u*v+z*v^2) := by
     unfold g11 g12 g22; grind
   rw [q,h]; grind

theorem nonzero_shear_rotational_metric_impossible (t y z : Int) (ht : t ≠ 0) (hz : z > 0) :
 y+t*z ≠ y := by
 intro h
 have hm : t*z = 0 := by omega
 have hh := Int.mul_eq_zero.mp hm
 omega
theorem mixed_second_difference_affine (l c x a h : Int) :
  (l*(x+h)+c)-(l*(x+a+h)+c)-(l*x+c)+(l*(x+a)+c)=0 := by grind
theorem quadratic_rectangle (x a h : Int) :
 (x+h)^2-(x+a+h)^2-x^2+(x+a)^2= -2*a*h := by grind
theorem cubic_rectangle (x a h : Int) :
 (x+h)^3-(x+a+h)^3-x^3+(x+a)^3= -3*a*h*(2*x+a+h) := by grind
theorem joint_fourier_sign_flip (m a h v : Int) :
  (-m)*(-a)*h*v=m*a*h*v := by grind
theorem shear_gaussian_normalization (t : Int) :
  (2+t^2)*2-t^2=4+t^2 := by grind

#print axioms dual_outer_quadratic
#print axioms dual_outer_mixed
#print axioms dual_outer_second
#print axioms metric_pull_x
#print axioms metric_pull_cross
#print axioms metric_pull_y
#print axioms scalar_determinant_orbit
#print axioms unimodular_metric_ellipsoid
#print axioms nonzero_shear_rotational_metric_impossible
#print axioms mixed_second_difference_affine
#print axioms quadratic_rectangle
#print axioms cubic_rectangle
#print axioms joint_fourier_sign_flip
#print axioms shear_gaussian_normalization
end Bgs.TangentMetricAndNonlinearTwistFinite
