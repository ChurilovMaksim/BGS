import Std
/-! Scalar finite Gaussian covariance normalization identities only. -/
theorem Gaussian_covariance (s t tau : Rat) :
 (s*s+t*t)*(1-tau)+(s-t)*(s-t)*tau=s*s+t*t-2*tau*s*t := by grind
theorem plateau_ratio_half (A B : Rat) : (A+B/4)-(A+B/2)/2=A/2 := by grind
theorem rank_one_null_rayleigh (d l : Rat) (h : l=0) : l*l-d= -d := by grind
#print axioms Gaussian_covariance
#print axioms plateau_ratio_half
#print axioms rank_one_null_rayleigh
