import Lean
namespace Bgs.AdaptiveStopFinite
theorem nearExponent : (2:Rat)-2*(3/5)-2*(1/20)=7/10 := by decide
theorem farMargin : (3/5:Rat)-(1/5)-(1+1/20)*(1/100)=779/2000 := by decide
theorem phaseMarkovMargin : (1/5:Rat)*(99/100)-3*(1/100)-2*(6/100)=48/1000 := by decide
theorem longChartMargin : (6/100:Rat)*(99/100)-(1+1/100)*(2/100)=392/10000 := by decide
theorem ratioGuard : (101:Nat)*1 < 400 := by decide
theorem telescopingGrowth (a b c : Rat) : (a-b)+(b-c)=a-c := by grind
#print axioms nearExponent
#print axioms farMargin
#print axioms phaseMarkovMargin
#print axioms longChartMargin
#print axioms ratioGuard
#print axioms telescopingGrowth
end Bgs.AdaptiveStopFinite
