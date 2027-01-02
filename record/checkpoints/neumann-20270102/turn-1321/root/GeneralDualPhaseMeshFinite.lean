import Std
/-! Finite algebra/occupancy kernels for the general arithmetic mesh theorem.
No formalization of algebraic number field norm, dual lattice asymptotic or Egorov. -/
namespace Bgs.GeneralDualPhaseMesh

theorem quotient_linear (a b c d x y z w : Int) :
  a*x+b*y+c*z+d*w-(c*z+d*w)=a*x+b*y := by grind

theorem rational_shift_rescale (a b n q z : Int) (h : a = b+n*z) :
  q*a=q*b+n*(q*z) := by grind

theorem group_product_bound (a b c d : Nat) (ha : a ≤ c) (hb : b ≤ d) :
    a*b ≤ c*d := Nat.mul_le_mul ha hb

theorem occupied_classes_bound (occupied points total : Nat) (h : occupied ≤ points) (h2 : 3*points ≤ total) :
  2*total ≤ 3*(total-occupied) := by omega

theorem occupancy_discrepancy_positive (occupied points total : Nat) (h : occupied ≤ points) (h2 : points < total) :
  0 < total-occupied := by omega

theorem nonzero_norm_cleared (a b c d : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) (h : c=a*b*d) (hd : 1 ≤ d) : 1 ≤ c := by
  have t := Nat.mul_le_mul ha hb
  have q := Nat.mul_le_mul t hd
  simpa [h] using q

theorem delta_dual_scaling (N R a b : Int) : (N*a)*(R*b)=(N*R)*(a*b) := by grind

theorem affine_centralizer_shift (a h x y c : Int) (h0 : h-a*h=c) (hr : y-a*x=c) :
  y-h=a*(x-h) := by grind

theorem scalar_covariance_mixed (p q r s : Int) :
    (p*r-q*s)^2+(p*s+q*r)^2=(p^2+q^2)*(r^2+s^2) := by grind

#print axioms quotient_linear
#print axioms rational_shift_rescale
#print axioms group_product_bound
#print axioms occupied_classes_bound
#print axioms occupancy_discrepancy_positive
#print axioms nonzero_norm_cleared
#print axioms delta_dual_scaling
#print axioms affine_centralizer_shift
#print axioms scalar_covariance_mixed
end Bgs.GeneralDualPhaseMesh
