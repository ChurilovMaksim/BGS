import Std
-- Scalar algebra behind symmetric cancellation of linear imaginary jump part.
theorem symmetricCancellation (a b : Int) : (a+b)+(a-b)=2*a := by grind
-- Exact norm-difference cross term when squared norms agree.
theorem equalNormDifference (n a b : Int) : (2*n-2*a)-(2*n-2*b)= -2*(a-b) := by grind
#print axioms symmetricCancellation
#print axioms equalNormDifference
