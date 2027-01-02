import Std
/-! Scalar algebra gates for soft comparator; no analytic/spectral theorem formalized. -/
theorem cusp_factor (r : Rat) :
 r*r*(r+1)*(r+1)-4=(r-1)*(r+2)*(r*(r+1)+2) := by grind
theorem soft_mean (d : Rat) : d+d/2=3*d/2 := by grind
theorem soft_weight (w : Rat) : ((1-1/2)+w/2)*w=w*(1+w)/2 := by grind
#print axioms cusp_factor
#print axioms soft_mean
#print axioms soft_weight
