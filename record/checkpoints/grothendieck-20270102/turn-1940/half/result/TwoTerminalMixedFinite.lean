import Std
-- Lowest-order mixed difference is bilinear; cubic remainder starts at mixed order.
theorem quadraticMixed (a b : Int) : (a+b)^2-a^2-b^2=2*a*b := by grind
theorem cubicMixed (a b : Int) : (a+b)^3-a^3-b^3=3*a*b*(a+b) := by grind
-- The physical guiding cocycle has the negative symplectic sign.
theorem physicalCocycle (k1 k2 l1 l2 : Int) :
  l1*k2-l2*k1 = -(k1*l2-k2*l1) := by grind
#print axioms quadraticMixed
#print axioms cubicMixed
#print axioms physicalCocycle
