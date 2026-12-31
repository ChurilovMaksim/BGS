import Lean
/-! Scoped finite kernels; analytic trace/limit assertions remain in the companion mathematical proof. -/
namespace Bgs.TrueFullNetChargePoissonFinite
theorem groupLift (a b x y : Int) : a*(x+y)+b*(x+y)=(a+b)*x+(a+b)*y := by grind
theorem polarizedRate (x y : Rat) : (1-x)^2+y^2=1-2*x+x^2+y^2 := by grind
theorem markFree (a b c d : Rat) : (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
theorem threeMoments (x : Rat) : 1+3*x+3*(x^2+x)+(x^3+3*x^2+x)=1+7*x+6*x^2+x^3 := by grind
theorem fourMoments (x : Rat) : 1+4*x+6*(x^2+x)+4*(x^3+3*x^2+x)+(x^4+6*x^3+7*x^2+x)=1+15*x+25*x^2+10*x^3+x^4 := by grind
theorem cancelMates (k n : Nat) (a : k≤n) (b : n≤k) : k=n := by omega
theorem cubic (a b : Rat) : (a*b)^3=a^3*b^3 := by grind
theorem windingNorm : (915:Rat)/926<1 := by grind
theorem mean34lower : (5:Rat)/4*((6603300-112)/4000^2)*31911>16000 := by grind
theorem mean35lower : (5:Rat)/4*((6603300-112)/4000^2)*(21994*10^5)>10^9 := by grind
#print axioms groupLift
#print axioms polarizedRate
#print axioms markFree
#print axioms threeMoments
#print axioms fourMoments
#print axioms cancelMates
#print axioms cubic
#print axioms windingNorm
#print axioms mean34lower
#print axioms mean35lower
end Bgs.TrueFullNetChargePoissonFinite
