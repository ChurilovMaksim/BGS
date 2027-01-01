import Std
namespace RareHierarchyMirror
open Lean.Grind
section Algebra
variable {R : Type} [Ring R]
theorem reverse_mirror_product (A B C D : R) (h : A*D=D*A) :
    A*C-D*B=A*(C-D)+D*(A-B) := by
  calc
    _=A*(C-D)+D*(A-B)+(A*D-D*A) := by grind
    _=_ := by rw [h]; grind
theorem reverse_mirror_jordan (A B C D : R) :
    (A*C+C*A)-(D*B+B*D)=(A*C-D*B)+(C*A-B*D) := by grind
theorem reverse_mirror_lie (A B C D : R) :
    (A*C-C*A)-(D*B-B*D)=(A*C-D*B)-(C*A-B*D) := by grind
theorem conjugate_lie_reversal (A B C D : R) :
    -(A*C-C*A)+(D*B-B*D)=(C*A-A*C)-(B*D-D*B) := by grind
theorem subtract_same_scalar (u v t : R) : (u-t)-(v-t)=u-v := by grind
theorem right_clip_telescope (B C X A : R) :
    B*C*X-X*A=(B*X-X*A)-B*(1-C)*X := by grind
theorem double_clip_telescope (B C X A : R) :
    C*B*C*X-X*A=C*(B*C*X-X*A)-(1-C)*X*A := by grind
theorem common_clip_excess (K C b : R) (h : K*C=b) :
    K*(1-C)=K-b := by calc
  _=K-K*C := by grind
  _=_ := by rw [h]
theorem double_clip_row (B C : R) :
    (C*B*C)*(C*B*C)=C*(B*(C*C)*B)*C := by grind
theorem symmetric_lie_mirror (A B : R) :
    (B*A-A*B)=-(A*B-B*A) := by grind
theorem simultaneous_word_transport (U T X A : R) (h : T*U=1) :
    (U*X*T)*(U*A*T)=U*(X*A)*T := by calc
  _=U*X*(T*U)*A*T := by grind
  _=_ := by rw [h]; grind
theorem true_joint_initial_reader (A B C D : R) :
    A-(-(-B+C-D))=A-B+C-D := by grind
theorem full_raw_product_scalar (A B s : R) :
    (A*B+B*A-s)*(A*B+B*A-s)
    =(A*B+B*A)*(A*B+B*A)-(A*B+B*A)*s-s*(A*B+B*A)+s*s := by grind
end Algebra
theorem first_squared_clipping_budget (x e : Nat) (h : x≤2*e) : 2*e+2*x≤6*e := by omega
theorem second_squared_clipping_budget (a b e : Nat) (ha : a≤6*e) (hb : b≤2*e) :
    2*a+2*b≤16*e := by omega
theorem two_product_paths_budget (a b e : Nat) (ha : a≤8*e) (hb : b≤8*e) :
    2*a+2*b≤32*e := by omega
theorem paired_heavy_side (u v w : Nat) (h : u+v=w) :
    w≤2*u ∨ w≤2*v := by omega
theorem entropy_refresh_loses_one_level_factor (C a n : Nat) :
    C^(n+1)*a=(C^n*a)*C := by rw [Nat.pow_succ]; grind
theorem double_binary_arity (d : Nat) : 2^(d+1)=2^d+2^d := by rw [Nat.pow_succ]; omega
theorem retained_exponent_margin (cost : Nat) (h : cost≤40) :
    9900≤9996-cost := by omega
#print axioms reverse_mirror_product
#print axioms reverse_mirror_jordan
#print axioms reverse_mirror_lie
#print axioms conjugate_lie_reversal
#print axioms subtract_same_scalar
#print axioms right_clip_telescope
#print axioms double_clip_telescope
#print axioms common_clip_excess
#print axioms double_clip_row
#print axioms symmetric_lie_mirror
#print axioms simultaneous_word_transport
#print axioms true_joint_initial_reader
#print axioms full_raw_product_scalar
#print axioms first_squared_clipping_budget
#print axioms second_squared_clipping_budget
#print axioms two_product_paths_budget
#print axioms paired_heavy_side
#print axioms entropy_refresh_loses_one_level_factor
#print axioms double_binary_arity
#print axioms retained_exponent_margin
end RareHierarchyMirror
