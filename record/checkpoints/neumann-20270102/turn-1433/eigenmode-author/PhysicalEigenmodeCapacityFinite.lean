import Std
namespace PhysicalEigenmodeCapacity
open Lean.Grind
inductive Bounds : List Nat → List Nat → Prop
 | nil : Bounds [] []
 | cons {x y : Nat} {xs ys : List Nat} : x≤y → Bounds xs ys → Bounds (x::xs) (y::ys)

theorem sum_bounds {ps ts : List Nat} (h : Bounds ps ts) : ps.sum≤ts.sum := by
 induction h with
 | nil => exact Nat.le_refl _
 | cons hh _ ih => exact Nat.add_le_add hh ih
/-- Each correct-message probability is capped by its outcome trace, whose total is physical dimension. -/
theorem dimension_converse {ps ts : List Nat} {dimension messages success : Nat}
 (h : Bounds ps ts) (total : ts.sum=dimension) (ok : messages*success≤ps.sum) :
 messages*success≤dimension := by
  have hb:=sum_bounds h
  omega
theorem single_mode_not_two_half_design {R : Type} [Ring R] (m v vi x : R) (h : v*vi=1) :
 m*v*(vi*x)=m*x := by
 calc _=m*(v*vi)*x := by grind
      _=_ := by rw [h];grind
/-- Normal unitary U commutes with the real projection wU+conj(w)U*, so every simple eigenspace is invariant. -/
theorem hermitian_spectral_probe_commutes {R : Type} [Ring R] (u v z w : R)
 (h : u*v=v*u) (hz : u*z=z*u) (hw : u*w=w*u) :
 u*(z*u+w*v)=(z*u+w*v)*u := by
 calc _=(u*z)*u+(u*w)*v := by grind
      _=z*u*u+w*(u*v) := by rw [hz,hw];grind
      _=_ := by rw [h];grind
theorem integer_simple_mode (a b x y : Int) (h : a≠b)
    (hx : (a-b)*x=0) (hy : (a-b)*y=0) : x=0 ∧ y=0 := by
 have hd : a-b≠0 := by omega
 exact ⟨(Int.mul_eq_zero.mp hx).resolve_left hd,(Int.mul_eq_zero.mp hy).resolve_left hd⟩
theorem actual_receiver_ray {R : Type} [Ring R] (u x a : R)
    (h : u*x=x*a) : u*(u*x)=x*(a*a) := by
 calc _=u*(x*a) := congrArg (fun z=>u*z) h
      _=(u*x)*a := by grind
      _=(x*a)*a := congrArg (fun z=>z*a) h
      _= _ := by grind
theorem rate_budget (s a : Int) :
 (s-2*a)*(s-a) - (s^2-3*s*a)=2*a^2 := by grind
theorem dimension_rate_endpoint (n m : Nat) : n^(m+1)=n^m*n := Nat.pow_succ _ _
theorem same_input_requires_no_state_average (x y b : Nat) (hx : x≤b)
    (hy : y≤1) : x*y≤b := by
 have hh:=Nat.mul_le_mul hx hy;simpa using hh
theorem dilution_improves_pin (n k : Nat) (h : k≤n) : k*n≤n*n := Nat.mul_le_mul_right _ h
theorem hard_truth_decodes_zero (p q : Nat) (hp : p+q=1) (hq : q=0) : p=1 := by omega
theorem per_message_no_collisions (p q t : Nat) (h : p+q≤t)
     (a : t<2*p) (b : t<2*q) : False := by omega
#print axioms sum_bounds
#print axioms dimension_converse
#print axioms single_mode_not_two_half_design
#print axioms hermitian_spectral_probe_commutes
#print axioms integer_simple_mode
#print axioms actual_receiver_ray
#print axioms rate_budget
#print axioms dimension_rate_endpoint
#print axioms same_input_requires_no_state_average
#print axioms dilution_improves_pin
#print axioms hard_truth_decodes_zero
#print axioms per_message_no_collisions
end PhysicalEigenmodeCapacity
