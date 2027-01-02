import Std
/-! Scoped algebra gates, not formalization of Haar/Schur limiting analysis. -/
theorem poisson_scale (e : Rat) (h : e≠0) : (1+(1-2*e))/(1-(1-2*e))=(1-e)/e := by grind
theorem majority_cot_split (e z f u : Rat) (he : e≠0) (hu : u=-(1-e)*z/e) : (1-e)*z+e*f=e*(f-u) := by grind
theorem feedback_target_scale (N r : Rat) (hr : r≠0) : (r/N)/r=1/N := by grind
theorem poisson_density_denominator (q c : Rat) : (1-q)^2+2*q*(1-c)=1+q*q-2*q*c := by grind
#print axioms poisson_scale
#print axioms majority_cot_split
#print axioms feedback_target_scale
#print axioms poisson_density_denominator
