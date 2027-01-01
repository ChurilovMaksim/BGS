import Std
/-! Bounded rational conditional mean-square expansion. No measure,
    finite flow or ergodic density theorem is formalized here. -/
theorem conditional_two_point_variance (p a b : Rat) :
    p*(a-(p*a+(1-p)*b))^2+(1-p)*(b-(p*a+(1-p)*b))^2 =
    p*a*a+(1-p)*b*b-(p*a+(1-p)*b)^2 := by grind

theorem same_mean_difference (x y m : Rat) (hx : x=m) (hy : y=m) : x-y=0 := by grind

theorem conditional_remainder_split (a b c : Rat) :
    a-c=(a-b)+(b-c) := by grind

#print axioms conditional_two_point_variance
#print axioms same_mean_difference
#print axioms conditional_remainder_split
