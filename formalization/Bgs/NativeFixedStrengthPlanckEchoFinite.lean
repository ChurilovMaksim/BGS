import Lean
/-! Exact finite constituents, not the analytic propagation, probabilistic law or BGS conjecture. -/
namespace Bgs.NativeFixedStrengthPlanckEchoFinite
theorem crossingFourth : ((2:Rat)+4/5)/4=7/10 := by grind
theorem varianceMoment : (1:Rat)/2/2=1/4 := by grind
theorem fourthTaylor : ((7:Rat)/10)/24=7/240 := by grind
theorem crossingDeterminant (a : Rat) : 1*(1:Rat)-(a/2)*(-a/2)=1+a^2/4 := by grind
theorem zeroDateCovariance (n q : Rat) (h : n≠0) : (n*q)/n=q := by grind
theorem weightedTraceRemoval (a b : Rat) : a^2+b^2-(a+b)^2= -2*a*b := by grind
theorem fixedTangent (t h : Rat) : (t+h)-t=h := by grind
theorem chronologicalPhaseProduct (u : Rat) (l : List Rat) : (u::l).prod=u*l.prod := by simp
theorem characteristicSign (x : Rat) : 1-x^2=(1-x)*(1+x) := by grind
theorem chordNormalization (a b : Rat) : (a-b)^2=a^2+b^2-2*a*b := by grind
theorem squareRankMeasure (r n : Rat) (h : n ≠ 0) : (r/n)^2=r^2/n^2 := by grind
#print axioms crossingFourth
#print axioms varianceMoment
#print axioms fourthTaylor
#print axioms crossingDeterminant
#print axioms zeroDateCovariance
#print axioms weightedTraceRemoval
#print axioms fixedTangent
#print axioms chronologicalPhaseProduct
#print axioms characteristicSign
#print axioms chordNormalization
#print axioms squareRankMeasure
end Bgs.NativeFixedStrengthPlanckEchoFinite
