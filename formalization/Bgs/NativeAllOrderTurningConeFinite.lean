import Std
/-! Exact finite Hermitian square, Christoffel–Darboux telescope and signed
recurrence/turning-cone kernels. Analytic Cauchy, chart inputs and asymptotic
conclusions are outside this module's trust boundary. -/
namespace Bgs.NativeAllOrderTurningCone

theorem hermitian_square (A R y s : Int) :
  2*A*(2*s*R*y-2*A*R^2*y^2) = s^2-(2*A*R*y-s)^2 := by grind only

theorem hermitian_cap (A R y s : Int) :
  2*A*(2*s*R*y-2*A*R^2*y^2) ≤ s^2 := by
  rw [hermitian_square]
  have h := Int.sq_nonneg (2*A*R*y-s)
  omega

/-- Differentiate the three-term recurrence and telescope its diagonal Wronskian. -/
theorem wronskian_step (n x p v w dp dv dw : Rat)
  (h : (n+1)*w=(2*n+1-x)*v-n*p)
  (hd : (n+1)*dw=(2*n+1-x)*dv-v-n*dp) :
  (n+1)*(dv*w-dw*v)=n*(dp*v-dv*p)+v^2 := by
  calc _ = dv*((n+1)*w)-((n+1)*dw)*v := by grind only
       _ = _ := by rw [h,hd]; grind only

theorem adjacent_cd (n x v w dv dw : Rat)
  (h : x*dv=(n+1)*(w-v)+x*v) (h' : x*dw=(n+1)*(w-v)) :
  x*((n+1)*(dv*w-dw*v))=(n+1)*((n+1)*(w-v)^2+x*v*w) := by
  calc _ = (n+1)*((x*dv)*w-(x*dw)*v) := by grind only
       _ = _ := by rw [h,h']; grind only

theorem frozen_increment (n x p v w : Int)
  (h : (n+1)*w+n*p=(x-2*n-1)*v) :
  (n+1)*(w-v)=(x-4*n-2)*v+n*(v-p) := by grind only

theorem frozen_nonnegative (n x p v w : Int) (hn : 0≤n) (hx : 4*n+2≤x)
  (hp : p≤v) (hv : 0≤v) (h : (n+1)*w+n*p=(x-2*n-1)*v) :
  0≤(n+1)*(w-v) := by
  rw [frozen_increment n x p v w h]
  have H := Int.mul_nonneg (show 0≤x-4*n-2 by omega) hv
  have K := Int.mul_nonneg hn (show 0≤v-p by omega)
  omega

theorem strict_difference_drop (a p v w : Int) (h : w=a*v-p) :
  (v-p)-(w-v)=(2-a)*v := by grind only

theorem margin_persists (v v' t : Int) (h : -(t: Int)≤v'-v ∧ v'-v≤t)
    (ht : 2*t<v) : t<v' := by omega

theorem negative_margin_persists (v v' t : Int) (h : -(t: Int)≤v'-v ∧ v'-v≤t)
    (ht : v< -2*t) : v'< -t := by omega

/-- Exact obstruction at the frozen upper endpoint a=2. -/
theorem endpoint_constant (v : Int) : 2*v-v=v := by omega

#print axioms hermitian_square
#print axioms hermitian_cap
#print axioms wronskian_step
#print axioms adjacent_cd
#print axioms frozen_increment
#print axioms frozen_nonnegative
#print axioms strict_difference_drop
#print axioms margin_persists
#print axioms negative_margin_persists
#print axioms endpoint_constant
end Bgs.NativeAllOrderTurningCone
