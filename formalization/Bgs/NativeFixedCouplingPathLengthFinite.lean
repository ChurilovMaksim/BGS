import Lean

/-! Exact finite curvature, denominators, centering, and density budgets
supporting the actual fixed-interval lower bounds. -/
namespace Bgs.NativeFixedCouplingPathLengthFinite
theorem curvatureSum (c:Rat) :
 ((984/5+98/25*c)+(984/5-98/25*c))/8=246/5 := by grind
theorem curvatureDifference : (2*6*250:Nat)=3*25*5*8 := by decide
theorem combinedEndpointFloor : (246*50-3:Nat)=12297 := by decide
theorem floorGreater24 : (12297:Nat)>24*500 := by decide
theorem zeroMeanShift (a b c:Rat) (h:a+b=0) :
 (a-c)+(b-c)= -2*c := by grind
theorem rotationLift (a b c:Rat): (a+c)-(b+c)=a-b := by grind
theorem metricModuloSquared (a b:Rat) : a*a-b*b=(a-b)*(a+b) := by grind
theorem densityFloor : (1499-1210)^2*1000>19*4251*1000/1 := by decide
theorem secondCatDiscriminant : (32:Nat)=34-2 := by decide
theorem fixedWeightsLower : (11*20-9*10:Nat)>10*20/2 := by decide
#print axioms curvatureSum
#print axioms curvatureDifference
#print axioms combinedEndpointFloor
#print axioms floorGreater24
#print axioms zeroMeanShift
#print axioms rotationLift
#print axioms metricModuloSquared
#print axioms densityFloor
#print axioms secondCatDiscriminant
#print axioms fixedWeightsLower
end Bgs.NativeFixedCouplingPathLengthFinite
