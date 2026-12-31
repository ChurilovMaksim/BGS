import Lean
/-! Scoped finite kernels; analytic trace/limit assertions remain in the companion mathematical proof. -/
namespace Bgs.ForcedUnmarkedNegativeFourFinite
theorem forcedIndex (x p v : Int) : (x+p)*v-x*v=p*v := by grind
theorem twoShoreCount (a b c d : Nat) : (a+b)*(c+d)=a*c+b*c+a*d+b*d := by grind
theorem properSquare (x r : Rat) : x^2-(x-r)^2=2*x*r-r^2 := by grind
theorem signedOutside (p b d y : Rat) : (p-b)-(d-y)=p-d-b+y := by grind
theorem sameMinusOne (m n : Nat) : (m+1)*n-n=m*n := by grind
theorem fullSplit (v f d : Rat) : (v-d)+(-f+d)=v-f := by grind
theorem clockTail : (272:Rat)/100*2*(1151/1000)*(3/1000)*20<38/100 := by grind
theorem sparseCost : (88:Rat)/100-374/1000-691/100000>499/1000 := by grind
theorem rateEndpoints : (41:Nat)^48<3*10^77 ∧ (41:Nat)^49>3*10^77 := by decide
theorem bandDiagonal (n f : Rat) : f-n+(-f+n)=0 := by grind
#print axioms forcedIndex
#print axioms twoShoreCount
#print axioms properSquare
#print axioms signedOutside
#print axioms sameMinusOne
#print axioms fullSplit
#print axioms clockTail
#print axioms sparseCost
#print axioms rateEndpoints
#print axioms bandDiagonal
end Bgs.ForcedUnmarkedNegativeFourFinite
