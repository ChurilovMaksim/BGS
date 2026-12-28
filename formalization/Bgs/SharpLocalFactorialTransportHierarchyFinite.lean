import Lean

/-! Exact rational threshold arithmetic and finite split identities only.
No formalization of the full analytic transfer or native fixed-pin law. -/
namespace Bgs.SharpLocalFactorialTransportHierarchyFinite

theorem finiteThreshold (p s k : Rat)
    (h : p*(s+1-k)≥k*(s-1)+1) :
    k*s+k*(p-1)≤p*(s+1)-1 := by grind

theorem thresholdReverse (p s k : Rat)
    (h : k*s+k*(p-1)≤p*(s+1)-1) :
    p*(s+1-k)≥k*(s-1)+1 := by grind

theorem goodGoodNumerator (s k : Rat) :
    (k*(s-1)+1)*(s-1)-(k*s-1)*(s+1-k)=s*(k-1)*(k-2) := by grind

theorem pGreaterK (s k : Rat) :
    k*(s-1)+1-k*(s+1-k)=(k-1)*(k-1) := by grind

theorem sharpFailureCleared (p s k : Rat)
    (h : p*(s+1-k)<k*(s-1)+1) :
    s*(p-k)<(k-1)*(p-1) := by grind

theorem sourceExponentCleared (p k a : Rat)
    (h : p-k≤k*(p-1)*a) :
    p-k*(p-1)*a≤k := by grind

theorem capFailureCleared (s k : Rat) (h : k>s+1) :
    1+s<k := by grind

theorem badEnergyStep (m E e : Rat) (h : m≤E) (h2 : 1≤e) :
    m+1≤E+e := by grind

end Bgs.SharpLocalFactorialTransportHierarchyFinite
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.finiteThreshold
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.thresholdReverse
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.goodGoodNumerator
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.pGreaterK
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.sharpFailureCleared
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.sourceExponentCleared
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.capFailureCleared
#print axioms Bgs.SharpLocalFactorialTransportHierarchyFinite.badEnergyStep
