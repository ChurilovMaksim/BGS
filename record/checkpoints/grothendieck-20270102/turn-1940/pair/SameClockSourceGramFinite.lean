import Std.Tactic
theorem conditional_gram_real_two (a b p q : Int) :
  a*a*p*p+a*b*p*q+b*a*q*p+b*b*q*q=(a*p+b*q)*(a*p+b*q) := by grind
theorem near_clock_width (m mp l : Int) (h1 : m-l < mp) (h2 : mp < m+l) :
  0 ≤ mp-(m-l+1) ∧ mp-(m-l+1) < 2*l-1 := by omega
theorem normalized_gap_derivative (d a b : Int) : d*a-d*b=d*(a-b) := by grind
#print axioms conditional_gram_real_two
#print axioms near_clock_width
#print axioms normalized_gap_derivative
