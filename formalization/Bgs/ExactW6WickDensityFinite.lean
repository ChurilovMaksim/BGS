import Std
namespace BGS.ExactW6WickDensityFinite

/-- Twice the action correction after applying the inverse boundary multiplier of the flat bundle. -/
theorem calibrated_closed_holonomy (q p a b s : Int) :
 2*s-((q+a)*(p+b)-q*p)+(a*p-b*q)=2*s-2*b*q-a*b := by grind
theorem no_halfwinding_drop : (2*(3:Int)*4+3*5)%2=1 := by decide
theorem odd_tower_half_action (N n : Int) (h:N%2=1) :
 (N*n)%2=n%2 := by rw [Int.mul_emod,h];simp
/-- Fourier class sign: the comb character is the negative of the positive flat-section characteristic. -/
theorem dual_character_alignment (a b k l : Int) :
 -(a*k+b*l)=(-a)*k+(-b)*l := by grind
theorem calibrated_eighth_exponent (N d : Int) :
 (3*N-1)*d+d-d=3*N*d-d := by grind
theorem h_to_inverse_dimension (a b c : Int) (h:a=b*c) : 2*a=2*b*c := by grind

/-- Finite analogue of the normalized derivative of a one-rank branch plus damped remainder. -/
theorem normalized_first_residual (u r s d t : Int) (h:(u+r)*d=u*s+t) :
 (u+r)*(d-s)=t-r*s := by grind
theorem sum_over_repeats (q r x y : Int) (h:q=r*(x-y)) : q=r*x-r*y := by grind
theorem repeated_zero_difference (n u v : Nat) (hn:0<n) (h:n*u=n*v) : u=v :=
 Nat.eq_of_mul_eq_mul_left hn h
theorem coboundary_closed_two (v w a b : Int) :
 (v+a-b)+(w+b-a)=v+w := by grind
theorem coboundary_closed_three (u v w a b c : Int) :
 (u+a-b)+(v+b-c)+(w+c-a)=u+v+w := by grind
theorem rootwise_lift_from_ratio (b a r : Int) (h:b=a*(1+r)) : b-a=a*r := by grind

/-- Fixed small Wick coefficients, no degree-level inference about mixed-root signed sums. -/
theorem cubic_wick_connects (a b c : Int) : 9*a*b*c+6*c^3=c*(9*a*b+6*c^2) := by grind
theorem linked_gradient_pair (a b c : Int) : a*c*b=b*c*a := by grind
theorem repeated_position_edge (a b : Int) (j : Int) : a*j+b*j=(a+b)*j := by grind
theorem period_two_offdiagonal (u v p : Int) : p*u*v+p*v*u=2*p*u*v := by grind
theorem cycle_row_cov_cost (n p c : Nat) (h:p≤c): n*p≤n*c :=
 Nat.mul_le_mul_left n h

/-- Exact two-character Parseval and the concrete rare-pin obstruction. -/
theorem real_two_character_parseval (a b : Int) :
 (a+b)^2+(a-b)^2=2*(a^2+b^2) := by grind
theorem full_complex_two_character_parseval (a b c d : Int) :
 (a+c)^2+(b+d)^2+(a-c)^2+(b-d)^2=2*(a^2+b^2+c^2+d^2) := by grind
theorem all_one_does_not_equal_mean_square :
 ((1:Int)+1)^2>1^2+1^2 := by decide
theorem variance_common_shift (a b mu : Int) :
 (a-mu)^2+(b-mu)^2=a^2+b^2-2*mu*(a+b)+2*mu^2 := by grind
#print axioms calibrated_closed_holonomy
#print axioms no_halfwinding_drop
#print axioms odd_tower_half_action
#print axioms dual_character_alignment
#print axioms calibrated_eighth_exponent
#print axioms h_to_inverse_dimension
#print axioms normalized_first_residual
#print axioms sum_over_repeats
#print axioms repeated_zero_difference
#print axioms coboundary_closed_two
#print axioms coboundary_closed_three
#print axioms rootwise_lift_from_ratio
#print axioms cubic_wick_connects
#print axioms linked_gradient_pair
#print axioms repeated_position_edge
#print axioms period_two_offdiagonal
#print axioms cycle_row_cov_cost
#print axioms real_two_character_parseval
#print axioms full_complex_two_character_parseval
#print axioms all_one_does_not_equal_mean_square
#print axioms variance_common_shift
end BGS.ExactW6WickDensityFinite
