import Std.Tactic

theorem balance_index (j k h : Int) (hh : k-j = 2*h ∨ k-j = 2*h+1) :
    (k-h)-(j+h) = 0 ∨ (k-h)-(j+h) = 1 := by omega

theorem balance_sum (j k h : Int) : (j+h)+(k-h)=j+k := by omega

theorem parity_cross_integer (a b : Int) : (2*a)*b = 2*(a*b) := by rw [Int.mul_assoc]

theorem rectangle_sign_identity (pu ps q : Int) :
    pu*((-q)*ps) = -(q*(pu*ps)) := by
  rw [Int.neg_mul, Int.mul_neg, ← Int.mul_assoc, Int.mul_comm pu q, Int.mul_assoc]

theorem finite_shift_telescopes (a b c d : Int) :
    (b-a)+(c-b)+(d-c)=d-a := by omega

#print axioms balance_index
#print axioms balance_sum
#print axioms parity_cross_integer
#print axioms rectangle_sign_identity
#print axioms finite_shift_telescopes
