import Std
namespace AntiRootPlanarFree
open Lean.Grind
section Quantum
variable {R : Type} [Ring R]
/-- A crossed actual Weyl commutator retains its scalar. -/
theorem crossing_trace_scalar (a b ai bi w : R)
    (comm : a*b = w*(b*a)) (ha : a*ai=1) (hb : b*bi=1) :
    a*b*ai*bi=w := by
  calc _ = w*b*(a*ai)*bi := by rw [comm]; grind
       _ = w*(b*bi) := by rw [ha]; grind
       _ = _ := by rw [hb]; grind
/-- Nested partners cancel before any commutation. -/
theorem nested_trace_scalar (a b ai bi : R) (ha : a*ai=1) (hb : b*bi=1) :
  a*b*bi*ai=1 := by
  calc _ = a*(b*bi)*ai := by grind
       _ = _ := by rw [hb]; grind
/-- A disconnected complete pair does not change any enclosing word. -/
theorem insert_identity_pair (x y b bi : R) (hb : b*bi=1) : x*b*bi*y=x*y := by
  calc _ = x*(b*bi)*y := by grind
       _ = _ := by rw [hb]; grind
end Quantum

def wedge (x y a b : Int) := x*b-y*a
theorem moving_phase (x y a b dx dy s e : Int) :
 wedge (x+s*e*dx) (y+s*e*dy) a b - wedge x y a b = s*e*wedge dx dy a b := by
  unfold wedge; grind
theorem linear_lift_step (e c j : Int) :
  (1+j*e*c)*(1+e*c)-(1+(j+1)*e*c) = e^2*(j*c^2) := by grind
theorem square_complete (a b c y k : Int) (quad : a*y^2+(c-k)*y+b=0) :
 (2*a*y+(c-k))^2 = (c-k)^2-4*a*b := by
  calc _ = (c-k)^2-4*a*b+4*a*(a*y^2+(c-k)*y+b) := by grind
       _ = _ := by rw [quad]; grind
theorem inverse_shift_exact (y yi a b c k : Int) (hu : y*yi=1)
    (h : a*y+b*yi+c=k) : a*y^2+(c-k)*y+b=0 := by
  calc _ = y*(a*y+b*yi+c-k)+b*(1-y*yi) := by grind
       _ = _ := by rw [h,hu]; grind
theorem true_C_is_unit_mod_forty_one : ((82:Int)*82-58*116)%41=37 := by decide
theorem primitive_axes : ((17:Int)^2)%41=2 ∧ ((17:Int)*(-12))%41=1 := by decide
theorem first_primitive_order : ((3+2*17:Nat)^5)%41=1 ∧ ((3+2*17:Nat)%41)≠1 := by decide
theorem quadratic_zero_branch_example : (41:Nat)^2%1681=0 ∧ ((2*41:Nat)^2%1681)=0 := by decide
/-- Finite microscopic within and across traversal combinatorics: twice a folded one-sided weight is the symmetric lag sum. -/
theorem signed_lag_mass (v l : Int) : 2*(v+2*l)=2*v+4*l := by grind
/-- A quartic time cell has two planar contractions, not the three classical ones. -/
def nc4 (a b c d : Nat) := (if a=b ∧ c=d then 1 else 0)+(if a=d ∧ b=c then 1 else 0)
theorem crossed_dates_zero : nc4 0 1 0 1=0 := by decide
theorem single_date_fourth : nc4 0 0 0 0=2 := by decide
theorem nested_dates_nonzero : nc4 0 1 1 0=1 := by decide
theorem second_moment_quartic_count (l : Int) :
  (4*l)*2+9*l*(l-1)=9*l*l-l := by grind
theorem opposite_sign_diagonal (a b : Int) : a*b+a*(-b)=0 := by grind
#print axioms crossing_trace_scalar
#print axioms moving_phase
#print axioms linear_lift_step
#print axioms square_complete
#print axioms inverse_shift_exact
#print axioms first_primitive_order
#print axioms crossed_dates_zero
#print axioms second_moment_quartic_count
end AntiRootPlanarFree
