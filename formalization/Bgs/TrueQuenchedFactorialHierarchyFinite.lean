import Lean
/-! Exact finite gates for distinct factorial source/exterior normalization, ordinary
moments and common-origin count comparisons. Not a full stochastic formalization. -/
namespace Bgs.TrueQuenchedFactorialHierarchyFinite
theorem twoSlotsNoRepeats (a b c d : Int) :
   (a+b)*(c+d)-(a*c+b*d)=a*d+b*c := by grind
theorem threeLabelsNoRepeats (a b c x y z : Int) :
   (a+b+c)*(x+y+z)-(a*x+b*y+c*z)=a*y+a*z+b*x+b*z+c*x+c*y := by grind
theorem factorialMomentThree (n : Int) :
    n^3=n*(n-1)*(n-2)+3*n*(n-1)+n := by grind
theorem twoFactorExpansion (u v du dv : Int) :
   (u+du)*(v+dv)-u*v = u*dv+du*v+du*dv := by grind
theorem threeFactorExpansion (a b c x y z : Int) :
   (a+x)*(b+y)*(c+z)-a*b*c =
      x*b*c+a*y*c+a*b*z+x*y*c+x*b*z+a*y*z+x*y*z := by grind
theorem twoSlotSignedAntisym (a b x y : Int) :
    (a*x*b*y)-(b*y*a*x)=0 := by grind
theorem rationalNormMeanBias (a b c : Rat) :
   (a+b)^2-(a^2+2*a*c) =2*a*(b-c)+b^2 := by grind
theorem cyclicSameOrderShift (a b c : Int) :
   2*(a^2+b^2+c^2)-2*(a*b+b*c+c*a)=(a-b)^2+(b-c)^2+(c-a)^2 := by grind
theorem fallingTripleAtSeven : 7*6*5+3*(7*6)+7=(7:Nat)^3 := by decide
#print axioms twoSlotsNoRepeats
#print axioms threeLabelsNoRepeats
#print axioms factorialMomentThree
#print axioms twoFactorExpansion
#print axioms threeFactorExpansion
#print axioms twoSlotSignedAntisym
#print axioms rationalNormMeanBias
#print axioms cyclicSameOrderShift
#print axioms fallingTripleAtSeven
end Bgs.TrueQuenchedFactorialHierarchyFinite
