import Std
-- Self-cycle scalar multiplicity including same-site quadratic pulse.
theorem selfCycleWeight (M N trP trP2 : Int) :
  (M-1)*trP^2+(trP^2+N*trP2)=M*trP^2+N*trP2 := by grind
-- Amplification for rank-r projection: Tr(P²)=r while the identity coefficient is r².
theorem projectionWeight (M N r : Int) :
  M*r*r+N*r=(M*r+N)*r := by grind
#print axioms selfCycleWeight
#print axioms projectionWeight
