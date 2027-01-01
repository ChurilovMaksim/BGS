import Std
namespace SpinProductObstruction
/-- Torus polynomials after the Weyl density has been included. Only the finite
coefficient arithmetic, not Haar or representation theory, is formalized here. -/
def f (q k : Nat) : Int :=
  if k ≤ q then (2:Int)*q-3*k else if k ≤ 2*q then (k:Int)-2*q else 0
def signedMoment6 (q : Nat) : Int :=
  (f q 0)^3 + 2*((List.range (2*q)).foldl (fun s i => s+(f q (i+1))^3) 0)

theorem at_zero : f 41 0 = 82 := by decide +kernel
theorem at_knot : f 41 41 = -41 := by decide +kernel
theorem last_kept : f 41 81 = -1 := by decide +kernel
theorem cut_off : f 41 82 = 0 ∧ f 41 83 = 0 := by decide +kernel
theorem haar_index_41 : signedMoment6 41 = 6*943041 := by decide +kernel
theorem haar_index_3 : signedMoment6 3 = 6*33 := by decide +kernel
theorem not_dimension : 41^3=68921 ∧ 68921<943041 := by decide
theorem dim_product (r m : Nat) : 41^m*(41^3)^r=41^(m+3*r) := by
  rw [← Nat.pow_mul, ← Nat.pow_add]
theorem block_decomposition (n : Nat) :
    n - 3*(3*n/10) + 3*(3*n/10)=n := by omega
theorem floor_bounds (n : Nat) : 10*(3*n/10) ≤ 3*n ∧ 3*n < 10*(3*n/10)+10 := by omega
theorem excess_exact : 943041^3>41^11 ∧ 943041^3<41^12 := by decide
theorem removed_scalar (k : Nat) (hk : k>0) : 2*k-1≥k := by omega
theorem c11 : 2*943041^3-1 > 41^11 := by decide
theorem finite_depth_block : (41^1)^2-1 < 41^10 := by decide
theorem derivative_parseval_nonzero : 0 < (List.range 161).foldl (fun s k => s+k^2) 0 := by decide +kernel
#print axioms at_zero
#print axioms at_knot
#print axioms last_kept
#print axioms cut_off
#print axioms haar_index_41
#print axioms haar_index_3
#print axioms not_dimension
#print axioms dim_product
#print axioms block_decomposition
#print axioms floor_bounds
#print axioms excess_exact
#print axioms removed_scalar
#print axioms c11
#print axioms finite_depth_block
#print axioms derivative_parseval_nonzero
end SpinProductObstruction
