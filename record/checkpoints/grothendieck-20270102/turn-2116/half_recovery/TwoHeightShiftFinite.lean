import Std
-- Exact numerator of 2 P_tau - P_(2 tau), after factoring 2 sinh tau.
theorem twoHeightKernelNumerator (c x : Int) :
  (2*c*c-1-x)-c*(c-x)=(c-1)*(c+1+x) := by grind
-- Spectral shift count differences at two interval endpoints.
theorem endpointShiftDifference (a b c d : Int) : (a-b)-(c-d)=(a-c)-(b-d) := by grind
#print axioms twoHeightKernelNumerator
#print axioms endpointShiftDifference
