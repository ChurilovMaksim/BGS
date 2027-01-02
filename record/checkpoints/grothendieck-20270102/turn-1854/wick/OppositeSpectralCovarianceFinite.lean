import Std
/-! Scoped exact net-zero and scale identities; not formalization of Egorov/Gibbs. -/
theorem triple_short_net (d e q : Int) (h : q+d+e=0) : q= -(d+e) := by omega
theorem triple_partial_shift (d e : Int) : (d+e)-e=d := by omega
theorem centered_second_split (a b r : Rat) : r*b+a*a-a*a*b=(r-a*a)*b+a*a := by grind
theorem broader_window_scale (a s : Rat) (ha : a≠0) (hs : s≠0) : (a*a*a+s*a*a)/(a*s*s)=(a/s)*(a/s)+a/s := by grind
#print axioms triple_short_net
#print axioms triple_partial_shift
#print axioms centered_second_split
#print axioms broader_window_scale
