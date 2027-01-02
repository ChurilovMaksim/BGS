import Std.Tactic
theorem inverse_two_seams (a b c d : Int) :
  a+b-c-d=(a-d)+(b-c) := by grind
theorem inverse_three_seams (a b c d e f : Int) :
  (b-d)+(c-e)+(a-f)=(a-d)+(b-e)+(c-f) := by grind
theorem balance_equal_opposite_reduce (m n a b : Int) (h : m+a=n+b) (he : m=n) :
  a=b := by omega
#print axioms inverse_two_seams
#print axioms inverse_three_seams
#print axioms balance_equal_opposite_reduce
