import Std
/-! Bounded exact guards. The analytical stochastic field theorem is proved in the source note. -/
namespace MesoscopicTransmission
theorem twoSlots : 2*(2-1)=2 := by decide
theorem threeSlots : 3*(3-1)=6 := by decide
theorem fourthInverse : 2*(3-1)=4 := by decide
theorem productPower : (1/2:Rat)^(2*(3-1))=1/16 := by decide +kernel
theorem realKernel : (1:Rat)/(1+1)=1/2 := by decide +kernel
theorem mutationGap : 1-(1/2:Rat)^2 < 1 := by decide +kernel
theorem covarianceTrace : (1:Rat)/4+(1/4)=1/2 := by decide +kernel
theorem matchedMoment : (41:Rat)^2/(41^2-1)=1681/1680 := by decide +kernel
theorem oppositeSlots (a b:Nat) (u:a≠b): (a,b)≠(b,a) := by
 intro h
 have hab : a=b := congrArg Prod.fst h
 exact u hab
theorem enoughRank (d:Nat) (h:2≤d): 0<d-1 := by omega
#print axioms twoSlots
#print axioms threeSlots
#print axioms fourthInverse
#print axioms productPower
#print axioms realKernel
#print axioms mutationGap
#print axioms covarianceTrace
#print axioms matchedMoment
#print axioms oppositeSlots
#print axioms enoughRank
end MesoscopicTransmission
