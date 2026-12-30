import Lean
/- Exact phase algebra. These controls do not formalize smooth functional calculus or its limits. -/
namespace Bgs.SharpIntrinsicPlanckEgorovFinite
abbrev V := Int × Int
def add (u v : V) : V := (u.1+v.1,u.2+v.2)
def det (u v : V) : Int := u.2*v.1-u.1*v.2
def mat (a b c d : Int) (u : V) : V := (a*u.1+b*u.2,c*u.1+d*u.2)
def charge : List V → V
| [] => (0,0)
| a::l => add a (charge l)
def phase : List V → Int
| [] => 0
| a::l => phase l +det a (charge l)

theorem add_assoc (u v w : V) : add u (add v w)=add (add u v) w := by
 cases u; cases v; cases w; simp [add,Int.add_assoc]
theorem det_add_left (u v w : V) : det (add u v) w=det u w+det v w := by
 simp [det,add]; grind
theorem det_add_right (u v w : V) : det u (add v w)=det u v+det u w := by
 simp [det,add]; grind
theorem Weyl_associative_phase (u v w : V) :
 det u v +det (add u v) w = det v w+det u (add v w) := by
 rw [det_add_left,det_add_right]; omega
theorem charge_append (a b : List V) : charge (a++b)=add (charge a) (charge b) := by
 induction a with
 | nil => simp [charge,add]
 | cons x a ih => simp only [List.cons_append,charge,ih,add_assoc]
theorem word_phase_append (a b : List V) :
 phase (a++b)=phase a+phase b+det (charge a) (charge b) := by
 induction a with
 | nil => simp [phase,charge,det]
 | cons x a ih =>
     simp only [List.cons_append,phase,charge,ih,charge_append,det_add_right,det_add_left]
     omega
theorem derivative_preserves_phase (a b c d : Int) (u v : V) :
 det (mat a b c d u) (mat a b c d v)=(a*d-b*c)*det u v := by
 simp [det,mat]; grind
theorem symplectic_derivative_phase (a b c d : Int) (u v : V) (h:a*d-b*c=1) :
 det (mat a b c d u) (mat a b c d v)=det u v := by rw [derivative_preserves_phase,h,Int.one_mul]
theorem determinant_direct_sum (a b c d e f g h : Int) (u v U V' : V) (q:a*d-b*c=1) (r:e*h-f*g=1) :
 det (mat a b c d u) (mat a b c d v)+det (mat e f g h U) (mat e f g h V')=det u v+det U V' := by
 rw [symplectic_derivative_phase _ _ _ _ _ _ q,symplectic_derivative_phase _ _ _ _ _ _ r]
theorem alias_twoN_linear (a b j k N : Int) :
 (a+2*N*j)*b+(a+2*N*j)*2*N*k-a*b=2*N*(j*b+a*k+2*N*j*k) := by grind
theorem cube_difference_budget (k : Int) (hk:k≥0) : (k+1)^3-k^3 ≥ (k+1)^2 := by
 have hs : 0 ≤ k*k := Int.mul_nonneg hk hk
 have h : (k+1)^3-k^3 - (k+1)^2=2*(k*k)+k := by grind
 omega
theorem square_grid_ratio (r a h : Int) : (r*r)*(a*h)=(a*r)*(h*r) := by grind
theorem rectangle_factorization (x y z : Int) : x*y-x*y*z-x+x*z=x*(y-1)*(1-z) := by grind
theorem omitted_weyl_phase_has_witness : det (0,1) (5,-3)=5 := by decide
theorem central_identity_word_no_phase : phase [(1,0),(0,1),(-1,0),(0,-1)]= -2 := by decide
theorem rectangle_nonzero_example : (2:Int)*3-2*3*4-2+2*4= -12 := by decide

#print axioms add_assoc
#print axioms det_add_left
#print axioms det_add_right
#print axioms Weyl_associative_phase
#print axioms charge_append
#print axioms word_phase_append
#print axioms derivative_preserves_phase
#print axioms symplectic_derivative_phase
#print axioms determinant_direct_sum
#print axioms alias_twoN_linear
#print axioms cube_difference_budget
#print axioms square_grid_ratio
#print axioms rectangle_factorization
#print axioms omitted_weyl_phase_has_witness
#print axioms central_identity_word_no_phase
#print axioms rectangle_nonzero_example
end Bgs.SharpIntrinsicPlanckEgorovFinite
