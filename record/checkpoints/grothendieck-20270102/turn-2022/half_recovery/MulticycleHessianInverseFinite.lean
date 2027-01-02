import Std
-- Scalar entry of (A-I)J(A-I)^T + J(A-I)^T+(A-I)J under det A=1.
theorem symplecticShiftIdentity (a b c d : Int) (h : a*d-b*c=1) :
  (a-1)*(d-1)-b*c+(d-1)+(a-1)=0 := by grind
-- For the characteristic polynomial of a 2D determinant-one matrix, det(A-I)=2-Tr(A).
theorem endpointDeterminant (a b c d : Int) (h : a*d-b*c=1) :
  (a-1)*(d-1)-b*c=2-a-d := by grind
-- Two-cycle log-rate cocycle is the additive scalar difference.
theorem rateCocycle (a b c : Int) : (a-b)+(b-c)=a-c := by grind
#print axioms symplecticShiftIdentity
#print axioms endpointDeterminant
#print axioms rateCocycle
