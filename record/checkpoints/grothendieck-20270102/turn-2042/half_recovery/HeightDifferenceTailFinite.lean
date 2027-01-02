import Std
-- Resolvent difference numerator after clearing the two denominators.
theorem resolventDifferenceNumerator (z w l : Int) :
  z*l*(1-w*l)-w*l*(1-z*l)=(z-w)*l := by grind
-- Exact lower endpoint cancellation for a two-input height difference.
theorem lowerEndpointMixedDifference (a b c d : Int) :
  (a+c)-(a+d)-(b+c)+(b+d)=0 := by grind
#print axioms resolventDifferenceNumerator
#print axioms lowerEndpointMixedDifference
