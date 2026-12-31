import Lean
/-! Scoped finite kernels; analytic trace/limit assertions remain in the companion mathematical proof. -/
namespace Bgs.CompleteConductorCosetsFinite
theorem digitLift (a b c t z : Int) : (a*z)*(1+t*c)+(b*z)*(1-t*c)-(a+b)*z=t*c*(a-b)*z := by grind
theorem orthogonality (a b c d : Int) : (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
theorem dualStationary (a b x : Int) : a*x*x-b=a*x^2-b := by grind
theorem lastFive : (1:Rat)/5<84/100 := by grind
theorem conductorPositive : (16:Rat)/100*((6603300-112)/4000^2)-1280000*(5/10^8)>0 := by grind
theorem literal34 : (5:Rat)/4*((16/100)*((6603300-112)/4000^2)-1280000*(7/10^26))*31911>2600 := by grind
theorem literalTail : (5:Rat)/4*(17/1000)*(2*10^9)>2600 := by grind
theorem deepSpectrum : (2600:Rat)-335>970*(231/100) := by grind
theorem sparseBudget (x y z : Rat) : x*(y+z)=x*y+x*z := by grind
#print axioms digitLift
#print axioms orthogonality
#print axioms dualStationary
#print axioms lastFive
#print axioms conductorPositive
#print axioms literal34
#print axioms literalTail
#print axioms deepSpectrum
#print axioms sparseBudget
end Bgs.CompleteConductorCosetsFinite
