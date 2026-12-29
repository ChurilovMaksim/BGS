import Lean

/-! Finite algebraic kernels for the self-translation W1/count diagnostic.
Kantorovich--Rubinstein duality and weak point-process arguments are analytic. -/
namespace Bgs.NativeSelfTranslationTransportVoidFinite

/-- Integer count deficit from one can occur only at zero. -/
theorem integerCountOneAbs (n : Int) (hn : 0≤n) :
  max (n-1) (1-n) = n-1 + (if n=0 then 2 else 0) := by
  by_cases h : n=0
  · simp [h]; omega
  · simp [h]; omega

/-- Decomposition of absolute integer count deviations. -/
theorem positiveNegativeCount (n p : Int) :
  max (n-p) (p-n) = n-p + 2*max 0 (p-n) := by omega

/-- Mean-one count: probability of count at least two is at most half;
integer mass representation. -/
theorem meanOneMedianCriterion (n high : Nat) (h : 2*high≤n) : high≤n-high := by omega

/-- Mean-p concentration bound rests on triangle and the mean displacement. -/
theorem centeredCostBound (avg median bound : Int)
 (hmean : max (avg-median) (median-avg) ≤ bound) :
  bound+max (avg-median) (median-avg)≤2*bound := by omega

/-- For nonnegative count mean p, the negative part is bounded by p. -/
theorem boundedNegativePart (n p : Int) (hn : 0≤n) (hp : 0≤p) :
  max 0 (p-n)≤p := by omega

end Bgs.NativeSelfTranslationTransportVoidFinite

#print axioms Bgs.NativeSelfTranslationTransportVoidFinite.integerCountOneAbs
#print axioms Bgs.NativeSelfTranslationTransportVoidFinite.positiveNegativeCount
#print axioms Bgs.NativeSelfTranslationTransportVoidFinite.meanOneMedianCriterion
#print axioms Bgs.NativeSelfTranslationTransportVoidFinite.centeredCostBound
#print axioms Bgs.NativeSelfTranslationTransportVoidFinite.boundedNegativePart
