import Std
/-! Scalar arithmetic gates for Poisson budget and soft damping only. -/
theorem reciprocal_soft_identity (u c : Rat) (h : u≠0) :
 (1-c+u*c)*(1-c+c/u)=1+(u+1/u-2)*c*(1-c) := by grind
theorem angular_derivative_scalar (p : Rat) : -(p-1)/2=(1-p)/2 := by grind
theorem phase_weight_center (a n r : Rat) (h : a*n=r) : a*n-r=0 := by grind
#print axioms reciprocal_soft_identity
#print axioms angular_derivative_scalar
#print axioms phase_weight_center
