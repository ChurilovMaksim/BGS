import Lean

/-! Exact scalar/phase/purity kernels for the type-A bracket inverse and its simple Lie obstruction.
The representation classification, Gaussian tensor argument and native asymptotics are not formalized here. -/
namespace Bgs.UniformBracketAndSimpleLieFinite

theorem casimirBudget (n : Rat) :
  ((2+2/n)+(2-6/n))/4=1-1/n := by grind

theorem realCubicPin (a : Rat) (h0 : 0≤a) (h1 : a≤1) :
 2*(1-a)≤2*(1-a*a) := by
 have hp := Rat.mul_le_mul_of_nonneg_left h1 h0
 grind

theorem polarRounding (s : Rat) (hs : 0≤s) (h1 : s≤1) :
 (1-s)*(1-s)≤1-s*s := by
 have hp := Rat.mul_le_mul_of_nonneg_left h1 hs
 grind

theorem actualBilinearPerturbation (x y u v : Rat) :
 x*y-u*v=(x-u)*y+u*(y-v) := by grind

theorem rankDifferenceBound (r u v delta : Rat)
 (h0 : r*(1-delta)≤u) (h1 : v≤r*(1+delta)) :
 v-u≤2*r*delta := by grind

theorem twoConsecutiveMultiples (d k l : Int) :
 ¬(d=41*k ∧ d+1=41*l) := by omega

theorem oppositePairZero (a : Int) : a+(-a)=0 := by omega

theorem costOrder (b : Rat) (h1 : b<1/100) :
 ((-2:Rat)/3 + 1/5000 + b/60)< -1/2 := by grind

#print axioms casimirBudget
#print axioms realCubicPin
#print axioms polarRounding
#print axioms actualBilinearPerturbation
#print axioms rankDifferenceBound
#print axioms twoConsecutiveMultiples
#print axioms oppositePairZero
#print axioms costOrder
end Bgs.UniformBracketAndSimpleLieFinite
