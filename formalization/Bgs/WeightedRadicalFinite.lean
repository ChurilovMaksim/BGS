import Lean
/-! Exact finite escape, graph and canonical constants. Analytic trace-class and limit statements are proved in accompanying source. -/
namespace Bgs.WeightedRadicalFinite
theorem cayleyGrowth (x y : Int) :
 (3*x+2*y)^2*2-(4*x+3*y)^2=2*x^2-y^2 := by grind
theorem graphNumerator : (841:Rat)/1000+2*37/1000 < 926/1000 := by grind
theorem stableBlock : (841:Rat)/1000+2*37/1000 < 92/100 := by grind
theorem logTail : 2*(8:Rat)/100*(200^3)=1280000 := by grind
theorem traceClassSum : 1+8*30*31=7441 := by decide
theorem clockFloor : ((6603300-112:Rat)/4000^2)*(5/4)/4>1/8 := by grind
theorem cubicCannotFlip : (1280000:Rat)*(5/10^8)<(6603300-112)/(4*4000^2) := by grind
theorem conductorCost : (4:Rat)*16*6*(41/5)<3150 := by grind
theorem sameScalar (a b w v z : Rat) (h:v*(a+b*w)=z) : (a+b*w)*v=z := by grind
theorem bound33 (a : Rat) (h:a≤83/10^21) : a<84/10^21 := by grind
theorem exact33Width : (163352308464803835984:Rat)/10^19-(163352308464803835982:Rat)/10^19=2/10^19 := by grind
#print axioms cayleyGrowth
#print axioms graphNumerator
#print axioms stableBlock
#print axioms logTail
#print axioms traceClassSum
#print axioms clockFloor
#print axioms cubicCannotFlip
#print axioms conductorCost
#print axioms sameScalar
#print axioms bound33
#print axioms exact33Width
end Bgs.WeightedRadicalFinite
