import Std
/-! Exact scalar phase exponent and rounding identities only. -/
theorem split_clock (m n d : Int) : d+(m+n-d)=m+n := by omega
theorem quotient_remainder_linear (p m q : Int) :
    p*m = q*(p*m/q)+(p*m%q) := by
  have h := Int.mul_ediv_add_emod (p*m) q
  exact h.symm
theorem residual_phase_scalar (x y lam e M : Rat) :
    -((lam*M-e)*y+(M-lam*M+e)*x) =
       -M*(lam*y+(1-lam)*x)+e*(y-x) := by grind
#print axioms split_clock
#print axioms quotient_remainder_linear
#print axioms residual_phase_scalar
