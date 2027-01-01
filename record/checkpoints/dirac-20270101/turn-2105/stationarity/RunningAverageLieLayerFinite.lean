import Std
/-! Finite algebraic kernels for harmonic running-average layer bounds. -/
namespace RunningAverageLieLayerFinite
/-- The linear domination factor is the number of retained laws. -/
theorem runningAverageWeight (a b c : Rat) : (2*((a+b)/2)+c)/3=(a+b+c)/3 := by grind
/-- Pair covariance coefficient bookkeeping. -/
theorem positivePairWeights (a b c d : Rat) : (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind
/-- The harmonic step is exactly additive, not a geometric doubling. -/
theorem harmonicNumerator (i k x : Rat) : (i+1)*x+k*x=(i+1+k)*x := by grind
/-- Scalar Ward recurrence with the unit stationary defect offset. -/
theorem wardOffset (i k eδ x : Rat) :
  (i+1)*x+k*(x+eδ)+(i+2)*eδ=(i+1+k)*x+(i+2+k)*eδ := by grind
end RunningAverageLieLayerFinite
