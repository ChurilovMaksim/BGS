import Std
-- Exact rank-one separated right endpoint product identity for a three-cycle.
theorem samePortCyclic3 (a b c x y z : Int) :
  (a*x)*(b*y)*(c*z)=(a*y)*(b*z)*(c*x) := by grind
-- The mixed rectangle bilinear polynomial is odd under simultaneous stable reflection.
theorem rectangleOdd3 (u v w s t r : Int) :
  u*(-s+t)+v*(-t+r)+w*(-r+s) = -(u*(s-t)+v*(t-r)+w*(r-s)) := by grind
#print axioms samePortCyclic3
#print axioms rectangleOdd3
