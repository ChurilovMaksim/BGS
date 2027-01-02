import Std
/-! Bounded scalar checks; not native matrix QE or Gaussian measure formalization. -/
theorem covariance_bilinear_expansion (a b e f : Rat) :
  (a+e)*(b+f)-a*b=a*f+e*b+e*f := by grind
theorem covariance_quadratic_expansion (a e : Rat) :
  (a+e)^2-a^2=2*a*e+e^2 := by grind
theorem aperture_rank_scale (a n r : Rat) (ha:a≠0) (hn:n≠0) (h:r=a*n) :
  1/(a*n)=1/r := by grind
#print axioms covariance_bilinear_expansion
#print axioms covariance_quadratic_expansion
#print axioms aperture_rank_scale
