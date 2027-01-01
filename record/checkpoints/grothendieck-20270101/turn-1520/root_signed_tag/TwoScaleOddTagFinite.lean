import Std

/-! Scoped finite scalar algebra for the odd proper-loop tag. No claim that
operator pinching, Fourier estimates, or native orbit selection are formalized. -/

theorem cube_factor_identity (x : Rat) :
  (1-x)*(1+x+x^2)=1-x^3 := by grind

theorem odd_tag_factor (x : Rat) :
  (1-x)^5-(-x)^5 = (1-x)^5+x^5 := by grind

theorem five_log_template (x : Rat) :
    (1+x+x^2)*(1+x-2*x^2+x^3+x^4) = 1+2*x+2*x^5+x^6 := by grind

theorem five_tag_negative (x : Rat) (h : x>0) : -x^5<0 := by
  have h2 : x*x>0 := Rat.mul_pos h h
  have h3 : x*x*x>0 := Rat.mul_pos h2 h
  have h4 : x*x*x*x>0 := Rat.mul_pos h3 h
  have h5 : x*x*x*x*x>0 := Rat.mul_pos h4 h
  grind

#print axioms cube_factor_identity
#print axioms odd_tag_factor
#print axioms five_log_template
#print axioms five_tag_negative
