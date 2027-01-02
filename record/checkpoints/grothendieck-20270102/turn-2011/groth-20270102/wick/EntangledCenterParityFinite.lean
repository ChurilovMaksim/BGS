import Std
/-! Scalar probability normalization and covariance imaginary identities. -/
theorem parity_weight_sum (t : Rat) : (1+t)/2+(1-t)/2=1 := by grind
theorem parity_weight_mean (t : Rat) : (1+t)/2-(1-t)/2=t := by grind
theorem paired_scalar_imag (ar ai br bi : Rat) :
    (ai*br-ar*bi)+(bi*ar-br*ai)=0 := by grind
theorem covariance_subtract (m f c : Rat) (h : f=m+c) (hz:f=0) :
    c = -m := by grind
#print axioms parity_weight_sum
#print axioms parity_weight_mean
#print axioms paired_scalar_imag
#print axioms covariance_subtract
