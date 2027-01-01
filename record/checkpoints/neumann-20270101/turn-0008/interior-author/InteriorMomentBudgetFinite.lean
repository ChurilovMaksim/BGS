import Std
/-! Exact finite proof-kernel guards for two analytic, separately scoped theorems. -/
namespace InteriorMomentBudget
theorem rowCount : (1:Rat)/2-1/4=1/4 := by decide +kernel
theorem gramBound : (4:Rat)*(1/4)^2=1/4 := by decide +kernel
theorem depthSharp : (1:Rat)/2+(1/2)=1 := by decide +kernel
theorem budgetVariance : (1:Rat)/4*(1/2)=1/8 := by decide +kernel
theorem halfCircleTrue : (1/2:Rat)^2/(1-(1/2:Rat)^2)=1/3 := by decide +kernel
theorem poissonMax : (1+1/2:Rat)/(1-1/2)=3 := by decide +kernel
theorem poissonMin : (1-1/2:Rat)/(1+1/2)=1/3 := by decide +kernel
theorem weakCircleLog : -(1/3:Rat)+(3-1/3)/16=(-1/6) := by decide +kernel
theorem sumTail (k p:Nat) (u:p+2≤k): p+1<k := by omega
theorem qMomentRank (L N:Nat) (u:L≤N) : L+N≤2*N := by omega
theorem goodHalfSquared : (1/2:Rat)^2=1/4 := by decide +kernel
theorem nilpotentDistinction (n:Nat) (h:2≤n):0<n-1 := by omega
#print axioms rowCount
#print axioms gramBound
#print axioms depthSharp
#print axioms budgetVariance
#print axioms halfCircleTrue
#print axioms poissonMax
#print axioms poissonMin
#print axioms weakCircleLog
#print axioms sumTail
#print axioms qMomentRank
#print axioms goodHalfSquared
#print axioms nilpotentDistinction
end InteriorMomentBudget
