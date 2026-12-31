import Lean

-- Only arithmetic guards, not the native matrix/topological argument.
theorem doubled_index (a : Int) : a*a + a*a = 2*(a*a) := by omega

theorem inverse_sign_index (a b : Int) : (-a)*(-b) = a*b := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem rank_flux_quarter (r a N : Nat) (hyp : 8*(r*a*a) ≤ N) :
  4*(2*(r*a*a)) ≤ N := by omega

theorem integer_flux_gap (x N : Int) (hyp0 : 0 < x) (hyp : 4*x ≤ N) (k : Int) :
  x ≤ Int.natAbs (k*N-x) := by
  by_cases hk : k ≤ 0
  · have hN : 0 ≤ N := by omega
    have hp : k*N ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg hk hN
    omega
  · have hN : 0 ≤ N := by omega
    have hk' : 1 ≤ k := by omega
    have hp : N ≤ k*N := by simpa using Int.mul_le_mul_of_nonneg_right hk' hN
    omega

#print axioms doubled_index
#print axioms inverse_sign_index
#print axioms rank_flux_quarter
#print axioms integer_flux_gap
