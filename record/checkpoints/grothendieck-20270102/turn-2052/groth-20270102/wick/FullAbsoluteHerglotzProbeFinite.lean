import Std
/-! Bounded scalar checks only; no Herglotz measure/coupling/QE formalization. -/
theorem signed_measure_center (a b c d : Rat) (h : a+b=0) :
  a*(c+1/2)+b*(d+1/2)=a*c+b*d := by grind
theorem variance_tail_expand (a b e f : Rat) :
  (1+e)*(1+f)*a*b=a*b+e*a*b+f*a*b+e*f*a*b := by grind
theorem centered_full_tail_decompose (a b c d e f g h : Rat) :
  (a+c)-(b+d)=(a-b)+(c-e)-(d-f)+(e-f-g+h)+(g-h) := by grind
#print axioms signed_measure_center
#print axioms variance_tail_expand
#print axioms centered_full_tail_decompose
