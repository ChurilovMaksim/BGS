import Std.Tactic

/-- Two-term Fejér row identity's scalar polynomial kernel. -/
theorem fejer_two_term (a b : Int) :
    (a+b)*(a+b)=a*a+b*b+2*a*b := by
  simp only [Int.add_mul, Int.mul_add]
  have h : b*a=a*b := Int.mul_comm _ _
  rw [Int.mul_assoc]
  omega

/-- Positive Fejér first trace minus one invariant label. -/
theorem centered_fejer_trace (n l : Int) :
    n+l-l=n := by omega

#print axioms fejer_two_term
#print axioms centered_fejer_trace
