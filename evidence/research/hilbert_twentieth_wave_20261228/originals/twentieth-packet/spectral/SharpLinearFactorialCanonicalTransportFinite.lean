import Lean

/-! Exact rational threshold arithmetic for the optimal linear rate.
The full analytic transport and native asymptotic results are not Lean-formalized. -/
namespace Bgs.SharpLinearFactorialCanonicalTransportFinite

theorem badMomentNumerator (p s k : Rat) :
    s*k*(p-1)-(k-1)*(p*(s+1)-1)=p*(s+1-k)-k*(s-1)-1 := by grind

theorem sourceMomentNumerator (p s k : Rat) :
    s*(p-k)-(k-1)*(p-1)=p*(s+1-k)-k*(s-1)-1 := by grind

theorem mixedRateCleared (p s k : Rat) (h : p*(s+1-k)≥k*(s-1)+1) :
    s*p-(k*(s-1)+1)≥p*(k-1) := by grind

theorem capRate (s k : Rat) (h : k≤s+1) :
    s*k≥(k-1)*(s+1) := by grind

theorem pairRateThreshold (p s : Rat) (h : p*(s-1)≥2*s-1) :
    s*p-(2*s-1)≥p := by grind

theorem canonicalSharpFailureCleared (p s : Rat) (h : p*(s-1)<2*s-1) :
    s*(p-2)<p-1 := by grind

theorem localRateCleared (blocks k facPrev eps : Rat) :
    blocks*k*facPrev*eps=(blocks*k)*facPrev*eps := by grind

end Bgs.SharpLinearFactorialCanonicalTransportFinite
#print axioms Bgs.SharpLinearFactorialCanonicalTransportFinite.badMomentNumerator
#print axioms Bgs.SharpLinearFactorialCanonicalTransportFinite.sourceMomentNumerator
#print axioms Bgs.SharpLinearFactorialCanonicalTransportFinite.mixedRateCleared
#print axioms Bgs.SharpLinearFactorialCanonicalTransportFinite.capRate
#print axioms Bgs.SharpLinearFactorialCanonicalTransportFinite.pairRateThreshold
#print axioms Bgs.SharpLinearFactorialCanonicalTransportFinite.canonicalSharpFailureCleared
#print axioms Bgs.SharpLinearFactorialCanonicalTransportFinite.localRateCleared
