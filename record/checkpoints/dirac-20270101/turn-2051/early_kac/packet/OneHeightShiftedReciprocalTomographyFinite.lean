import Std
namespace OneHeightShiftedReciprocalTomographyFinite
/-- Simultaneous translation of an observed label and all source labels preserves
    the exact shifted spectral-difference kernel argument. -/
theorem commonTranslation (x y u t : Int) : x+t+u-(y+t)=x+u-y := by omega
/-- Unfolding one period changes an integer lift by a whole circumference. -/
theorem periodicLabelLift (x y u n k l : Int) :
  x+k*n+u-y+l*n=x+u-y+(k+l)*n := by grind
/-- Counting repeated labels separately, before dividing by their total count.
    This is the cleared-denominator finite component of Campbell inversion. -/
theorem repeatedLabelWeight (m v : Nat) : (List.replicate m v).sum=m*v := by
  induction m with
  | zero => simp
  | succ m ih => simp [List.replicate_succ, ih, Nat.succ_mul, Nat.add_comm]
/-- Pointwise finite product difference: the algebraic telescoping identity.
    This scalar component does not formalize the matrix trace-norm inequality. -/
theorem productTelescope3 (a b c x y z : Int) :
  a*b*c-x*y*z=(a-x)*b*c+x*(b-y)*c+x*y*(c-z) := by grind
/-- Repeated use of a bounded observable costs its multiplicity in the bound. -/
theorem repeatedRankBudget (k a r n C : Nat) (h : r≤C*n) :
  k*a*r≤(k*a)*(C*n) := Nat.mul_le_mul_left (k*a) h
/-- Any finite telescope accumulates the rank budgets additively. -/
theorem anchorWithTwoFactors (a r s t k l : Nat) :
  a*r+k*(a*s)+l*(a*t)=a*(r+k*s+l*t) := by grind
end OneHeightShiftedReciprocalTomographyFinite
