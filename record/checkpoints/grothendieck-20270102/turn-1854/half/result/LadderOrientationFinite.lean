import Std
-- Four-state exact orientation sum for two independent switches r=x+iy, t=u+iv.
theorem squareOrientation (x y u v : Int) :
  -y - v + (x*x+y*y)*v + (u*u+v*v)*y
  = -(1-u*u-v*v)*y - (1-x*x-y*y)*v := by grind
-- Two untouched switches: alternating signed parity product.
theorem twoUntouched (a b : Int) : 1-a-b+a*b=(1-a)*(1-b) := by grind
-- Exact root clock identity after any even switch state, parametrized by signed duration difference.
theorem rootedClock (a b : Int) : 4*a*b=(a+b)^2-(a-b)^2 := by grind
#print axioms squareOrientation
#print axioms twoUntouched
#print axioms rootedClock
