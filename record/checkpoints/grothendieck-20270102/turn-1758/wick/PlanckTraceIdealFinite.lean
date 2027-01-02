import Std
/-! Scoped periodization and normalization algebra only. -/
theorem midpoint_periodization (u v L r s : Rat) :
  ((u-s*L)+(v+(r-s)*L))/2 = u+(v-u+r*L)/2-s*L := by grind
theorem difference_periodization (u v L r s : Rat) : (v+(r-s)*L)-(u-s*L)=v-u+r*L := by grind
theorem periodization_bijection (r s : Int) : (r-s)-(-s)=r := by omega
theorem block_rank_scaling (z : Rat) (h : z≠0) : (z*z)/(z*z)=1 := by grind
#print axioms midpoint_periodization
#print axioms difference_periodization
#print axioms periodization_bijection
#print axioms block_rank_scaling
