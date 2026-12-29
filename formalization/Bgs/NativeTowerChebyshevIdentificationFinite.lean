import Lean

/-! Finite coefficient, branch and phase algebra, not the expanding dynamical limit. -/
namespace Bgs.NativeTowerChebyshevIdentificationFinite

theorem signOfMultiple : 41=4*10+1 := by decide

theorem evenCoefficientVanishes : 41%2=1 ∧ 40%2=0 := by decide

theorem centerCoefficient (a c:Rat) : (-41)*c*a=-(41*a*c) := by grind

theorem amplitudeBranchSquare (b a:Rat) : (b+a)*(b+a)=b*b+a*a+2*a*b := by grind

theorem amplitudeOtherSquare (b a:Rat) : (b-a)*(b-a)=b*b+a*a-2*a*b := by grind

theorem positiveBranchB (b a:Rat) : ((b+a)+(b-a))/2=b := by grind

theorem correctionTiny (x v h e:Rat) : (x+h*(v+e))-(x+h*v)=h*e := by grind

theorem rootLeadingFactor : (2:Nat)^40=1099511627776 := by decide

#print axioms signOfMultiple
#print axioms evenCoefficientVanishes
#print axioms centerCoefficient
#print axioms amplitudeBranchSquare
#print axioms amplitudeOtherSquare
#print axioms positiveBranchB
#print axioms correctionTiny
#print axioms rootLeadingFactor
end Bgs.NativeTowerChebyshevIdentificationFinite
