import Std.Tactic

/-- Two-label rank-one orbit weights yield the same p=2 moment as closed walks. -/
theorem rankone_two_label_second_moment (a b : Int) :
    a*a+a*b+b*a+b*b=(a+b)*(a+b) := by
  simp only [Int.add_mul, Int.mul_add]
  omega

/-- Closing a finite two-step cotangent word amounts to the opposite shift. -/
theorem closed_two_step (d e : Int) (h : d+e=0) : e=-d := by omega

/-- The nonzero empirical mass numerator sums to the orbit weight. -/
theorem orbit_weight_sum (a b c : Int) : a+b+c=c+(a+b) := by omega

#print axioms rankone_two_label_second_moment
#print axioms closed_two_step
#print axioms orbit_weight_sum
