import Lean

/-! Finite signed-interface and island-energy algebra for the all-word comparison.
The quantum asymptotic and smooth coefficient decay are not formalized. -/
namespace Bgs.AllWordsControlledHeisenbergFinite

theorem balancedInterfaceExponent (l r z u:Int) (h:l+r=0) : l*z+r*(z+u)=r*u := by
 have hz:(l+r)*z=0 := by simp[h]
 grind

theorem commonPhaseDrops (a b p:Int) (h:a+b=0) : a*p+b*p=0 := by
 calc a*p+b*p=(a+b)*p := by grind
      _ = 0 := by simp[h]

theorem fourJumpValues (u:Int) : u+(-u)+(-u)+u=0 := by omega

theorem oppositeIslandDeterminant (k d:Int) : k*d+k*(-d)=0 := by grind

theorem matchingLocalBoundarySums (a b:Rat) : a+b+b+a=2*a+2*b := by grind

theorem plateauMomentDifference (a b c:Rat) : (1-2*a+2*a*c)-(1-2*b+2*b*c)=2*(b-a)*(1-c) := by grind

theorem squaredDrop (s t:Rat) : s*s-t*t=(s-t)*(s+t) := by grind

theorem splitRatioGap : ((1/3:Rat)-(1/8:Rat))=5/24 := by grind

#print axioms balancedInterfaceExponent
#print axioms commonPhaseDrops
#print axioms fourJumpValues
#print axioms oppositeIslandDeterminant
#print axioms matchingLocalBoundarySums
#print axioms plateauMomentDifference
#print axioms squaredDrop
#print axioms splitRatioGap
end Bgs.AllWordsControlledHeisenbergFinite
