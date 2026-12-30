import Lean
/-! Exact algebraic kernels of deterministic (not random-source) cyclic radical crossover. -/
namespace Bgs.RadicalTrueCriticalFinite
theorem catPairing (x y v w : Int) :
 (3*x+2*y)*(3*v-4*w)+(4*x+3*y)*(-2*v+3*w)=x*v+y*w := by grind
theorem lagReal (a b c d : Int) : (a+c)^2+(b+d)^2=(a^2+b^2)+(c^2+d^2)+2*(a*c+b*d) := by grind
theorem varianceProjection (p x y : Rat) : p*(x^2+y^2)-p*x^2=p*y^2 := by grind
theorem orbitDifference (a b : Rat) : (1-a)^2+b^2 = 1 -2*a + (a^2+b^2) := by grind
theorem quadraticBudget (a b c : Rat) : (a-b)*(a-c)=a^2-a*(b+c)+b*c := by grind
theorem criticalRate : (6603300-112:Rat)/4000^2 > 41/100 := by grind
theorem firstLevelTail : (157511996:Rat)/7245215 > 2174/100 := by grind
theorem groupLayers (q n : Nat) : 41^2*(q*n)^2=(41*q)^2*n^2 := by grind
theorem scalarSplit (r t d f : Rat) (h:r=t-d) : f-r=f-t+d := by grind
theorem conflictFourth (s : Rat) : (s^2)*(s^2)=s^4 := by grind
#print axioms catPairing
#print axioms lagReal
#print axioms varianceProjection
#print axioms orbitDifference
#print axioms quadraticBudget
#print axioms criticalRate
#print axioms firstLevelTail
#print axioms groupLayers
#print axioms scalarSplit
#print axioms conflictFourth
end Bgs.RadicalTrueCriticalFinite
