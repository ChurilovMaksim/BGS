import Lean

/-! Finite cross-terms, determinants, energy costs and a trace cancellation
for the sparse controlled-family comparison, not native long-time dynamics. -/
namespace Bgs.NativeControlledHeisenbergInstabilityFinite

theorem opposedBeamSum (L K a b g:Int) :
 L*K*(a+g)+L*K*(a-g)+L*(b-b)=2*L*K*a := by grind

theorem emissionNormalization (l k n w:Rat) :
 (2*l*k*l*k)*w*n=(2*l*k*k)*(l*w*n) := by grind

theorem sameBulkEnergyDifference (p x y a b:Rat) :
 ((p+x)*(p+x)+a*a)-((p+y)*(p+y)+b*b)=2*p*(x-y)+(x*x+a*a)-(y*y+b*b) := by grind

theorem reflectionAveragedSquare (p x:Rat) :
 ((p+x)*(p+x)+(p-x)*(p-x))/2 = p*p+x*x := by grind

theorem trueSineDrop (c s:Rat) (h:c*c+s*s=1) : 1-c*c=s*s := by grind

theorem principalCostSquare (n e a:Rat) : (e/n)*(a*a)=e*a*a/n := by grind

theorem bulkParity (n l k:Nat) (he:2*l*k≤2*n+1) : (2*n+1-2*l*k)%2=1 := by
 have h:2*l*k=2*(l*k) := by grind
 rw[h] at he ⊢; omega

theorem zeroTargetClockSum (a b c:Rat) (h:b+c=0) : a*(b+c)=0 := by simp[h]

#print axioms opposedBeamSum
#print axioms emissionNormalization
#print axioms sameBulkEnergyDifference
#print axioms reflectionAveragedSquare
#print axioms trueSineDrop
#print axioms principalCostSquare
#print axioms bulkParity
#print axioms zeroTargetClockSum
end Bgs.NativeControlledHeisenbergInstabilityFinite
