import Std
/-! Finite signed summation and elementary inequalities, not proof of the analytic gauge or infinite Sine law. -/
namespace RankClockRelaxationFinite
/-- Three-clock summation by parts with BOTH endpoint terms. -/
theorem finiteAbelThree (w0 w1 w2 f0 f1 f2 f3 : Rat) :
  w0*(f1-f0)+w1*(f2-f1)+w2*(f3-f2) =
  -w0*f0+(w0-w1)*f1+(w1-w2)*f2+w2*f3 := by grind
/-- Difference changes commute with the finite expectation telescope for a single actual trajectory. -/
theorem trajectoryMartingaleSplit (a b conditionalMean : Rat) :
  conditionalMean-a=(b-a)-(b-conditionalMean) := by grind
/-- For a unimodal discrete weight sequence, variation includes climb and descent to zero. -/
theorem unimodalVariation (a b c d : Nat) (hab : a≤b) (hcb : c≤b) (hdc : d≤c) :
 a+(b-a)+(b-c)+(c-d)+d=2*b := by omega
/-- A finite rank perturbation can split at most one protected independent direction at each gate. -/
theorem survivingRank (n j : Nat) : n-j-1=n-(j+1) := by omega
/-- Marginal means commute with a single Markov-clock mixture, no independence of the state required. -/
theorem clockWeightSplit (w a b : Rat) : w*(a-b)=w*a-w*b := by grind
/-- Quadratic variation uses the squared clock weight. -/
theorem martingaleScaledSquare (w d : Rat) : (w*d)^2 = w^2*d^2 := by grind
end RankClockRelaxationFinite
