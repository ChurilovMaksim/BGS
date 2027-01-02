import Std.Tactic

/-- Sum of adjacent square intervals telescopes; used for the rank-one loss. -/
theorem square_interlace_two (a b c : Int) :
    (a*a-b*b)+(b*b-c*c)=a*a-c*c := by omega

/-- Positive two-block rank-one HS norm identity, scalar polynomial core. -/
theorem block_square_loss (a b : Int) :
    (a+b)*(a+b)-a*a=b*b+2*a*b := by
  simp only [Int.add_mul, Int.mul_add]
  have h : b*a=a*b := Int.mul_comm _ _
  rw [Int.mul_assoc]
  omega

#print axioms square_interlace_two
#print axioms block_square_loss
