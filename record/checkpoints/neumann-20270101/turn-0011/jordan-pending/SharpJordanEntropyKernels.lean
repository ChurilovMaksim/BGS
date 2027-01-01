import Std
namespace SharpJordanEntropy
open Lean.Grind
section Algebra
variable {R : Type} [Ring R]
def ant (A B : R) := A*B+B*A
def comm (A B : R) := A*B-B*A
theorem doubled_casimir (A X : R) :
    ant A (ant A X)+comm A (comm A X)=2*(A*A*X+X*A*A) := by
  unfold ant comm; grind
theorem polar_independent_telescope (U V B C : R) :
    ant U V-ant B C=ant (U-B) C+ant U (V-C) := by unfold ant; grind
theorem involution_defect_probe (U V : R) (h : V*V=1) :
    ant U V*V=U+V*U*V := by
  calc
    _ = U*(V*V)+V*U*V := by unfold ant; grind
    _ = _ := by rw [h]; grind
theorem parity_transform_square (J : R) (h : J*J=0) (h₂ : J+J=0) :
    (1+J)*(1+J)=1 := by
  calc
    _ = 1+(J+J)+(J*J) := by grind
    _ = _ := by rw [h,h₂]; grind
theorem projection_path_step (P v w : R) :
    v-P*w=(v-w)+(1-P)*w := by grind
theorem mean_shifted_square (A K : R) :
    (A-K)*(A-K)=A*A-A*K-K*A+K*K := by grind
theorem jordan_symmetric_input (A B : R) : ant A B=ant B A := by
  unfold ant; grind
theorem signed_casimir_order (A B : R) :
    ant A (ant A B)-comm A (comm A B)=4*A*B*A := by
  unfold ant comm; grind
end Algebra
theorem complement_parity_code (a k : Nat) : (a+2*k)%2=a%2 := by omega
theorem parity_odd_collision : (1+1)%2=0 ∧ (0+0)%2=0 := by decide
theorem cleared_binary_entropy_sixteenth : 16^16<2^8*15^15 := by decide
theorem logarithmic_memory_budget (r b : Nat) (h : 8*(b+1)≤r) :
    4*b<r := by omega
theorem exact_polar_scalar (r : Int) :
    (r*r-1)^2=(r-1)^2*(r+1)^2 := by grind
theorem scalar_square_completion (a t w : Int) :
    t*t-4*a*(t*w-a*w*w)=(t-2*a*w)^2 := by grind
theorem two_subfields_bound (u v w : Nat) (h : u+v=w) :
    w≤2*u ∨ w≤2*v := by omega
theorem scalar_not_joint_receipt : (1+1)*2=(2*2) ∧ (1+1)≠(2*2) := by decide
theorem ideal_clifford_diagonal_count (r : Nat) (h : r≥1) :
    r*(r-1)+r=r*r := by
  have hh : r-1+1=r := by omega
  calc
    _ = r*(r-1+1) := by rw [Nat.mul_add,Nat.mul_one]
    _ = _ := by rw [hh]
#print axioms doubled_casimir
#print axioms polar_independent_telescope
#print axioms involution_defect_probe
#print axioms parity_transform_square
#print axioms projection_path_step
#print axioms mean_shifted_square
#print axioms jordan_symmetric_input
#print axioms signed_casimir_order
#print axioms complement_parity_code
#print axioms parity_odd_collision
#print axioms cleared_binary_entropy_sixteenth
#print axioms logarithmic_memory_budget
#print axioms exact_polar_scalar
#print axioms scalar_square_completion
#print axioms two_subfields_bound
#print axioms scalar_not_joint_receipt
#print axioms ideal_clifford_diagonal_count
end SharpJordanEntropy
