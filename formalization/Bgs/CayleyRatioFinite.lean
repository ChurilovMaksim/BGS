import Std
/-! Exact finite rational scalar Cayley numerator identities, no spectral
conditioning or full signed native limit theorem. -/
namespace Bgs.CayleyRatioFinite
theorem real_part (c y : Rat) (h : c*c+y*y=1) :
  y*y-(1-c)*(1-c)=c*((1-c)*(1-c)+y*y) := by grind
theorem imaginary_part (c y : Rat) (h : c*c+y*y=1) :
  2*(-y)*(1-c)=(-y)*((1-c)*(1-c)+y*y) := by grind
theorem no_zero_denominator (c y : Rat) (h : c*c+y*y=1) (hc:c≠1) :
  (1-c)*(1-c)+y*y≠0 := by grind
end Bgs.CayleyRatioFinite
#print axioms Bgs.CayleyRatioFinite.real_part
#print axioms Bgs.CayleyRatioFinite.imaginary_part
#print axioms Bgs.CayleyRatioFinite.no_zero_denominator
