import Std
/-! Bounded scalar kernels only. No analytic HS matching or native stationarity formalization. -/
theorem common_coherent_drift (a n r x : Rat) (h:r=a*n) :
  x/n/a=x/r := by grind
theorem production_gap_drift_delete (d p q : Rat) :
  (d+p)-(d+q)=p-q := by grind
theorem signed_cot_linear_remainder (t a b : Rat) :
  (a+t)-(b+t)=a-b := by grind
theorem optical_count_sign_identity (k l : Rat) (h:k≤l) :
  k-(k+l)/2=-(l-k)/2 := by grind
#print axioms common_coherent_drift
#print axioms production_gap_drift_delete
#print axioms signed_cot_linear_remainder
#print axioms optical_count_sign_identity
