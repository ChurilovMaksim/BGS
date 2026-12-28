import Lean

/-! Finite rational interpolation exponents and kernel/phase budgets only.
No formalization of native occupancy, the full probability inequality, or BGS. -/
namespace Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite

/-- Numerator of the mixed Holder exponent minus k-1. -/
theorem mixedExponentNumerator (p s k : Rat) :
   p*s-s*k+k-1-p*(k-1)=p*(s+1-k)-k*(s-1)-1 := by grind

/-- Raising the interpolation inequality to the denominator p-k+1
leaves the L1 moment exponent p-k and the kth moment exponent one. -/
theorem interpolationWeightCleared (p k : Rat) :
    (p-k)+1=p-k+1 ∧ (p-k)+(k-1)=p-1 := by grind

/-- Squared bad-kernel score is bounded by the diagonal AM-GM kernel. -/
theorem symmetricKernelDefect (a b : Rat) :
    a*a+b*b-2*a*b=(a-b)*(a-b) := by grind

/-- Two nonnegative displacement budget terms are dominated by their sum. -/
theorem phaseBudgetSquare (a b : Rat) (ha : 0≤a) (hb : 0≤b) :
    a*a+b*b≤(a+b)*(a+b) := by
  have h := Rat.mul_nonneg ha hb
  grind

/-- The linear transport bound composes with the additive phase rate. -/
theorem linearBudget (e a b C v : Rat) (hC : 0≤C)
    (he : e≤a+b) (hv : v≤C*e) : v≤C*(a+b) := by
  have h := Rat.mul_le_mul_of_nonneg_left he hC
  grind

/-- Clearing the source p>k condition after choosing sufficiently large s. -/
theorem sourceThreshold (p s k : Rat) (h : s*(p-k)≥(k-1)*(p-1)) :
    p*(s+1-k)≥k*(s-1)+1 := by grind

end Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite
#print axioms Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite.mixedExponentNumerator
#print axioms Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite.interpolationWeightCleared
#print axioms Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite.symmetricKernelDefect
#print axioms Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite.phaseBudgetSquare
#print axioms Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite.linearBudget
#print axioms Bgs.NativeIndependentGeneratorPhaseOptimalLinearFactorialRateFinite.sourceThreshold
