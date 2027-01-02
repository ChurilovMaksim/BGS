import Std
/-! Bounded algebra only, not determinant or spectral asymptotic formalization. -/
theorem rank_one_ratio_difference (c a b : Rat) :
  (1-c*a)-(1-c*b)=c*(b-a) := by grind
theorem guarded_fraction_difference (a b r s : Rat) (hr:r≠0) (hs:s≠0) :
  a/r-b/s=(a*s-b*r)/(r*s) := by grind
theorem field_update_difference (a b c d : Rat) :
  (a+b)-(a+c)=b-c+d-d := by grind
#print axioms rank_one_ratio_difference
#print axioms guarded_fraction_difference
#print axioms field_update_difference
