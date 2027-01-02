import Std
-- Exact forward difference of a centered quadratic keeps the finite h term.
theorem quadraticForward (a u h : Int) : a*(u+h)^2-a*u^2=2*a*u*h+a*h*h := by grind
-- Exact contact square difference with additive branch ratio correction.
theorem squareCorrection (d e dc ec : Int) : (d+e)*(dc+ec)-d*dc=d*ec+e*dc+e*ec := by grind
-- Two prehistory products exchange without altering their scalar product.
theorem prehistorySwap (g1 g2 q1 q2 : Int) : (g1*q2)*(g2*q1)=(g1*q1)*(g2*q2) := by grind
#print axioms quadraticForward
#print axioms squareCorrection
#print axioms prehistorySwap
