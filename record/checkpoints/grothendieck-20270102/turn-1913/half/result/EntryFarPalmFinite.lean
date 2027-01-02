import Std
-- One antisymmetric pair contribution exactly equals its weighted difference.
theorem oddPair (r s h : Int) : r*h+s*(-h)=(r-s)*h := by grind
-- The first three survival telescope terms retain the final negative endpoint.
theorem survivalThree (t0 t1 t2 t3 : Int) :
  (t0-t1)+3*(t1-t2)+5*(t2-t3)=t0+2*t1+2*t2-5*t3 := by grind
#print axioms oddPair
#print axioms survivalThree
