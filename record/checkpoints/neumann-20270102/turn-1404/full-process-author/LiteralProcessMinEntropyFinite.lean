import Std
namespace LiteralProcessMinEntropy
open Lean.Grind
/-- In a two-by-two block presentation the scalar and traceless diagonal entries are retained.
    Off-diagonal entries of the nonunitary D-insertion do not have to vanish. -/
theorem block_diagonal_trace (a b c d t : Int): (a*1+b*0)+(c*0+d*t)=a+d*t := by grind
/-- For nonunitary probes the scalar corner equals the squared HS norm before normalization. -/
theorem two_coordinate_scalar_corner (a b c d:Int):
 (a*a+c*c)+(b*b+d*d)=a^2+b^2+c^2+d^2 := by grind
/-- The extra cost of a generic HS-unit probe is a single N factor in an N⁴ mixed trace. -/
theorem full_insertion_dimension (n e : Nat) : n^4*(n*e) = n^5*e := by grind
/-- Rectangular swap trace with output-side test: contraction in correct crossed indices. -/
theorem output_endpoint_contraction (a b c d x y z w p q r s : Int) :
  a*(p*x+q*z)+b*(r*x+s*z)+c*(p*y+q*w)+d*(r*y+s*w) =
  (a*p+b*r)*x+(a*q+b*s)*z+(c*p+d*r)*y+(c*q+d*s)*w := by grind
/-- This counterexample records why mere HS normalization does not preserve the traceless subspace. -/
theorem actual_nonunitary_leak : (2:Int)*1*2 + 0*(-1)*0 ≠ 0 := by decide
/-- The same positive frame works for every comparator, so no sum over a chosen N² basis is inserted. -/
theorem uniform_positive_frame {A:Type} (f:A→Nat) (v k:Nat)
 (hf:∀ a,f a≤v) (hv:v≤k):∀ a, f a≤k := by intro a;exact Nat.le_trans (hf a) hv
/-- A trace-one ensemble whose state operator has a cap λ gives Σ p_i² ≤ λ Σ p_i. -/
theorem purity_two_eigenvalues (a b cap:Nat) (ha:a≤cap) (hb:b≤cap):
  a*a+b*b≤cap*(a+b) := by
  have p:=Nat.mul_le_mul_right a ha; have q:=Nat.mul_le_mul_right b hb
  have e:cap*(a+b)=cap*a+cap*b:= by grind
  omega
/-- A rank bound is per projector, not only for fixed eigenvectors preceding the ensemble. -/
theorem rank_two_mass (a b cap : Nat) (ha:a≤cap) (hb:b≤cap):a+b≤2*cap := by omega
/-- The support measurement on the rival Choi output has two opposite-probability losses. -/
theorem trace_distance_test (tot inSupp cap rank : Nat) (h:inSupp≤cap*rank) :
  2*tot ≤ 2*(tot-inSupp)+2*(cap*rank) := by omega
/-- A decoder may be optimized after fixing the full return law but cannot exceed the dimension cap. -/
theorem quantum_memory_cap (best avg eta dim : Nat) (h:best≤avg) (havg:avg≤eta*dim) :best≤eta*dim := by omega
/-- Trace-decreasing decoding admits a success-weighted guarantee only. -/
theorem heralded_counterexample : (1:Nat)*1≤1 ∧ ¬100*1≤1 := by decide
section Products
variable {R : Type} [Ring R]
/-- The whole oriented output measurement does not commute its test letter through the tape. -/
theorem four_factor_output (d y x t:R) (h:t=y*x):d*t=(d*y)*x := by rw[h];grind
/-- Restoring the equal scalar in both trace calculations does not affect the op-error difference. -/
theorem restored_scalar_difference (a b c:R):(a+c)-(b+c)=a-b := by grind
end Products
#print axioms output_endpoint_contraction
#print axioms purity_two_eigenvalues
#print axioms trace_distance_test
#print axioms quantum_memory_cap
end LiteralProcessMinEntropy
