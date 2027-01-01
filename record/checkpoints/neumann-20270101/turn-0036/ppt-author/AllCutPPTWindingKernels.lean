import Std
namespace AllCutPPTWinding
open Lean.Grind
section Algebra
variable {R : Type} [Ring R]
theorem conjugation_telescope (U V X Y : R) :
    U*V-X*Y=U*(V-Y)+(U-X)*Y := by grind
theorem whole_prefix_face (I0 P Z : R) :
    I0*(P*Z)-P*(I0*Z)=(I0*P-P*I0)*Z := by grind
theorem whole_suffix_transport (K U E : R) :
    K*U*E=K*E+K*(U-1)*E := by grind
theorem ordinary_word_norm_defect (U V : R) :
    U*V-1=U*(V-1)+(U-1) := by grind
theorem comm_split (A B C : R) :
    A*B*C-C*A*B=A*(B*C-C*B)+(A*C-C*A)*B := by grind
theorem unitary_comm_product (X Y Z Xi Yi Zi : R) (h : Xi*X=1) (k : Zi*Z=1) :
    X*Y*Z*Yi*Xi*Zi=(X*(Y*Z*Yi*Zi)*Xi)*(X*Z*Xi*Zi) := by
  calc
    _=X*Y*Z*Yi*(Zi*Z)*Xi*Zi := by rw [k]; grind
    _=X*Y*Z*Yi*Zi*(Xi*X)*Z*Xi*Zi := by rw [h]; grind
    _=_ := by grind
theorem anti_phase_eigenvalue_sign (c x : Int) :
    c*x-(-(c*x))=2*c*x := by grind
theorem additive_bott_induction (a b : Int) :
    (a+1)*b=a*b+b := by grind
theorem mirror_orientation_both_legs (a b : Int) :
    (-a)*(-b)=a*b ∧ (-a)*b=-(a*b) := by constructor <;> grind
theorem half_trace_norm_scale (r x y : Int) :
    r*(x+y)^2=r*x^2+2*r*x*y+r*y^2 := by grind
end Algebra
theorem cut_count : 4+3=7 := by decide
theorem low_weight_rare_phase (d a N : Nat) (h : 2*d*a≤N) : d*a≤N-d*a := by
  rw [Nat.mul_assoc] at h
  omega
theorem all_boundaries_two (n : Nat) (h : n≥1) : (n-1)+2=n+1 := by omega
theorem selected_code_markov (m b r t : Nat) (h : m*t≤b*r) : m*t≤r*b := by simpa [Nat.mul_comm] using h
theorem local_word_length (a b c L : Nat) (ha : a+b+c≤L) : a+b≤L ∧ b+c≤L := by omega
theorem exponent_separation : 24+4<10000 ∧ 24<1000 ∧ 4+24=28 := by decide
theorem squared_Frobenius_Cauchy_two (n k : Int) :
    2*(n*n+k*k)-(n+k)*(n+k)=(n-k)*(n-k) := by grind
theorem swap_negative_spectrum (n : Nat) (h : n≥1) :
    n*(n-1)+2*n=n*(n+1) := by
  have hh : n-1+2=n+1 := by omega
  calc
    _=n*(n-1+2) := by rw [Nat.mul_add]; grind
    _=_ := by rw [hh]
#print axioms conjugation_telescope
#print axioms whole_prefix_face
#print axioms whole_suffix_transport
#print axioms ordinary_word_norm_defect
#print axioms comm_split
#print axioms unitary_comm_product
#print axioms anti_phase_eigenvalue_sign
#print axioms additive_bott_induction
#print axioms mirror_orientation_both_legs
#print axioms half_trace_norm_scale
#print axioms cut_count
#print axioms low_weight_rare_phase
#print axioms all_boundaries_two
#print axioms selected_code_markov
#print axioms local_word_length
#print axioms exponent_separation
#print axioms squared_Frobenius_Cauchy_two
#print axioms swap_negative_spectrum
end AllCutPPTWinding
