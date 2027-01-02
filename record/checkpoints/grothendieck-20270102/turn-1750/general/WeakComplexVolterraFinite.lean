import Std.Tactic

/-- Scalar algebra behind V−G=G L V. -/
theorem regularized_inverse_remainder (v g l : Int) (h : g+g*l*v=v) :
    v-g=g*l*v := by omega

/-- A clipped bounded nonnegative pair obeys a two-cost bound under a quadratic triangle. -/
theorem clipped_cost_two (a b c : Nat)
    (h : c≤2*a+2*b) : min 1 c≤2*min 1 a+2*min 1 b := by omega

#print axioms regularized_inverse_remainder
#print axioms clipped_cost_two
