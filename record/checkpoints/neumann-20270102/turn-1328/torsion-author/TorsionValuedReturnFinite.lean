import Std
namespace TorsionValuedReturn
open Lean.Grind
section Noncomm
variable {R : Type} [Ring R]
/-- Push the cumulative bare adjoint at one actual insertion. -/
theorem push_right (a b bi w : R) (h : bi*b=1) : a*b*w=(a*(b*w*bi))*b := by
  calc _ = a*b*w*(bi*b) := by rw [h]; grind
       _ = _ := by grind
/-- Moving a homogeneous torsion-valued inner coefficient through the actual fresh conjugation. -/
theorem transport_inner (x xi f g y : R) (h : x*f=g*x) (inv : x*xi=1) :
  x*f*xi*y=g*y := by
  calc _ = g*(x*xi)*y := by rw [h]; grind
       _ = _ := by rw [inv]; grind
/-- Exact location of the surviving two-insertion inner state, not scalar extraction from outer factors. -/
theorem response_inner (l x c y r b : R) (h : x*c*y=b) :
  l*x*c*y*r=l*b*r := by
  calc _ = l*(x*c*y)*r := by grind
       _ = _ := by rw [h]
end Noncomm
def wedge (x y u v : Int) := x*v-y*u
theorem scaled_torsion_wedge (d x y u v : Int) :
 wedge (d*x) (d*y) (d*u) (d*v)=d^2*wedge x y u v := by
  unfold wedge; grind
theorem finite_tangent_trace (a b c d k : Int)
    (h : (1+k*a)*(1+k*d)-(k*b)*(k*c)=1) :
  k*(a+d) = k^2*(b*c-a*d) := by
  calc _ = (1+k*a)*(1+k*d)-(k*b)*(k*c)-1 + k^2*(b*c-a*d) := by grind
       _ = _ := by rw [h]; grind
def qu (a b c x y : Int) := c*x^2-2*a*x*y-b*y^2
theorem quadratic_translation (a b c x y u v : Int) :
 qu a b c x y-qu a b c (x-u) (y-v)=
 2*(c*x*u-a*(x*v+y*u)-b*y*v)-qu a b c u v := by unfold qu; grind
theorem center_two_chirps (a b c x y u v : Int) :
 2*(qu a b c x y+qu a b c (x-u) (y-v))
 = qu a b c (2*x-u) (2*y-v)+qu a b c u v := by unfold qu; grind
theorem separated_two_covariances (a b c d : Int) :
  a*(b+c)*d=a*b*d+a*c*d := by grind
theorem fourth_root_does_not_make_fifth_zero : (5:Nat)%5=0 ∧ (4:Nat)%5≠0 := by decide
theorem hard_order_five (a b : Nat) (ha : a < b) (hb : b ≤ a+4) :
  (b-a)%5≠0 := by omega
theorem next_order_five (a : Nat) : (a+5-a)%5=0 := by omega
theorem finite_depth_packing (d q a b : Nat) (h : q^2≤d) :
  q^2*(a+b)≤d*(a+b) := by exact Nat.mul_le_mul_right (a+b) h
theorem iqcal (n a b : Nat) (h : a+b=n) : b+a=n := by omega
theorem extensive_variance_split (p q : Int) :
 p^2+2*p*q+q^2=(p+q)^2 := by grind
theorem full_return_ode_degree (i j k : Nat) (h₁ : i<j) (h₂ : j≤k) :
 (k-j+i)+(j-i)=k := by omega
theorem two_grading_components : ((1:Nat)+4)%5=0 ∧ ((1:Nat)+3)%5≠0 := by decide
#print axioms push_right
#print axioms transport_inner
#print axioms finite_tangent_trace
#print axioms center_two_chirps
#print axioms hard_order_five
#print axioms full_return_ode_degree
end TorsionValuedReturn
