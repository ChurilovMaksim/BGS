import Std
namespace CyclicSchurFlag
open Lean.Grind
/-- Exact triangular factors model a two-column flag, not a simultaneous eigenbasis. -/
structure UT where
  a : Int
  b : Int
  c : Int
def mul (u v : UT) : UT := ⟨u.a*v.a, u.a*v.b+u.b*v.c, u.c*v.c⟩
def one : UT := ⟨1,0,1⟩
def word : List UT → UT
  | [] => one
  | u::us => mul u (word us)
theorem top_diag_all_blocks (us : List UT) : (word us).a=(us.map UT.a).prod := by
  induction us with | nil => rfl | cons u us ih => simp [word,mul,ih]
theorem bottom_diag_all_blocks (us : List UT) : (word us).c=(us.map UT.c).prod := by
  induction us with | nil => rfl | cons u us ih => simp [word,mul,ih]
theorem offdiag_mixes (u v w : UT) :
  (mul u (mul v w)).b=u.a*v.a*w.b+u.a*v.b*w.c+u.b*v.c*w.c := by
  simp [mul]; grind
theorem lower_closure_forces_zero (v a : Int) (ha : a≠0) (h : v*a=0) : v=0 := by
  rcases Int.mul_eq_zero.mp h with k|k
  · exact k
  · contradiction
theorem triangular_orthogonality_forces_diagonal (a b : Int) (ha : a≠0) (h : a*b=0) : b=0 := by
  rcases Int.mul_eq_zero.mp h with k|k
  · contradiction
  · exact k
theorem weighted_unitary_branch_loss (p q u v w i : Int) (h : p+q=w) (g : p*u+q*v=i) :
    p*(2-2*u)+q*(2-2*v)=2*w-2*i := by grind
theorem zeno_projection_two_branches (p f : Int) : f+(2*p*f-f)=2*p*f := by grind
theorem squared_two_step_Cauchy (a b : Int) : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind
theorem diagonal_scalar_loss (D a e : Int) (h : e=2*(D-a)) : 2*a=2*D-e := by grind
theorem signed_equal_norm_cancellation (p q : Nat) : ((p:Int)+q)-((p:Int)-q)=2*q := by grind
theorem rejected_tiny_mass (n : Nat) : n^5=n*n^4 := by grind
theorem rotation_not_endpoint : ([0,1] : List Nat)≠[1,0] := by decide
section Noncommutative
variable {R : Type} [Ring R]
theorem transport_one_step (F G D A : R) :
  D*F-G=(D-A)*F+(A*F-G) := by grind
theorem unshifted_telescope_two (A B X Y Z : R) :
  B*A*X-Z=B*(A*X-Y)+(B*Y-Z) := by grind
theorem pulled_common_date (H Hi G X F : R) (h : Hi*H=1) :
  Hi*G*H*X-X=Hi*((G-1)*(H*X-F)+(G-1)*F) := by
  calc
    _=Hi*G*H*X-(Hi*H)*X := by rw [h]; grind
    _=_ := by grind
end Noncommutative
theorem endpoint_swap_trace_two (a b c d e f g h : Int) :
   a*e+b*g+c*f+d*h=e*a+f*c+g*b+h*d := by grind
theorem defective_eigenvector_forces_missing_column (s x y a : Int)
  (hs : s≠0) (hx : a*x+s*y=x*a) : y=0 := by
  apply triangular_orthogonality_forces_diagonal s y hs
  grind
#print axioms top_diag_all_blocks
#print axioms bottom_diag_all_blocks
#print axioms offdiag_mixes
#print axioms lower_closure_forces_zero
#print axioms triangular_orthogonality_forces_diagonal
#print axioms weighted_unitary_branch_loss
#print axioms zeno_projection_two_branches
#print axioms squared_two_step_Cauchy
#print axioms diagonal_scalar_loss
#print axioms signed_equal_norm_cancellation
#print axioms rejected_tiny_mass
#print axioms rotation_not_endpoint
#print axioms transport_one_step
#print axioms unshifted_telescope_two
#print axioms pulled_common_date
#print axioms endpoint_swap_trace_two
#print axioms defective_eigenvector_forces_missing_column
end CyclicSchurFlag
