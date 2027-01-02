import Std
-- Rank-one polynomial relative derivative, scalar degree-two control.
theorem quadraticGenerator (a b : Int) : (a+b)^2-a^2=2*a*b+b^2 := by grind
-- Exact symmetric cot-tail denominator numerator after clearing factors.
theorem cotTailPair (a h : Int) : (a+h)-(a-h)=2*h := by grind
-- Trace-positive contraction comparison scalar numerator.
theorem positiveContractionDifference (r d : Int) : r-r*(1-d)=r*d := by grind
#print axioms quadraticGenerator
#print axioms cotTailPair
#print axioms positiveContractionDifference
