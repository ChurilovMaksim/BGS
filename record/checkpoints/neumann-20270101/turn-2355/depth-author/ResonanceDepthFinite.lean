import Std
/-! Finite rational guards, not the analytic small-ball or the true pole census itself. -/
namespace ResonanceDepth
theorem nearInterval : (12:Rat)*3/2*2=36 := by decide +kernel
theorem farIntegral : (22/7:Rat)*(6/5)/2<2 := by decide +kernel
theorem nearRadiusEvent : 1-3*(1/6:Rat)=1/2 := by decide +kernel
theorem halfPlaneHeight : (1-1/5:Rat)/(1+1/5)>1/2 := by decide +kernel
theorem countDepth : (5:Rat)/41+36/41=1 := by decide +kernel
theorem farAndNear : (36:Rat)+4=40 := by decide +kernel
theorem probabilityThreshold : (1/76:Rat)^2*76^2=1 := by decide +kernel
theorem mixedDeepCensus : (1/4:Rat)*0+(1/2)*1+(1/4)*2=1 := by decide +kernel
theorem prefixWithinCover (j h:Nat) (u:j<h) : j≠h := by omega
theorem falseCollapsedMultiplicity (m:Nat) (h:2≤m): m-1>0 := by omega
#print axioms nearInterval
#print axioms farIntegral
#print axioms nearRadiusEvent
#print axioms halfPlaneHeight
#print axioms countDepth
#print axioms farAndNear
#print axioms probabilityThreshold
#print axioms mixedDeepCensus
#print axioms prefixWithinCover
#print axioms falseCollapsedMultiplicity
end ResonanceDepth
