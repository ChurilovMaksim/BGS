import Std

/-! Finite combinatorial exponent and rational counting kernels only. The
native W6, Hellinger, conditional character and primitive fusion theorems
are not formalized by these lemmas. -/
namespace Bgs.FineGcdAllOrderMarkedNetworkFinite

/-- A spanning forest on s vertices with q components has s-q edges. -/
theorem forestRatioExponent (s q : Nat) (hq : q≤s) : 2*(s-q)+2*q=2*s := by omega

/-- Combining the generic absolute score bound with its clock count loses q powers. -/
theorem rankFreePowerGain (s q : Int) (hq : 1≤q) : q+(s-2*q)-s≤-1 := by omega

/-- The worst fine graph logarithmic exponent occurs at a single component. -/
theorem worstLogExponent (s q : Nat) (hq : 1≤q) : 2*(s-q)≤2*s-2 := by omega

/-- Removing zero fused doublets adds one normalized inverse power per pair. -/
theorem collapsedPairGain (s u p : Int) (h : s=u+2*p) : p+u-s = -p := by omega

/-- Combining the pair and nonisolated component gains is never critical. -/
theorem primitiveRankFreePower (s u p q : Int) (h : s=u+2*p)
    (hp : 0≤p) (hq : 1≤q) : p+q+(u-2*q)-s≤-1 := by omega

/-- The isolated special case has one exponentially improved transform; the
remaining factor count is the original count minus one. -/
theorem isolatedSupCount (s : Nat) (hs : 1≤s) : (s-1)+1=s := by omega

end Bgs.FineGcdAllOrderMarkedNetworkFinite
#print axioms Bgs.FineGcdAllOrderMarkedNetworkFinite.forestRatioExponent
#print axioms Bgs.FineGcdAllOrderMarkedNetworkFinite.rankFreePowerGain
#print axioms Bgs.FineGcdAllOrderMarkedNetworkFinite.worstLogExponent
#print axioms Bgs.FineGcdAllOrderMarkedNetworkFinite.collapsedPairGain
#print axioms Bgs.FineGcdAllOrderMarkedNetworkFinite.primitiveRankFreePower
#print axioms Bgs.FineGcdAllOrderMarkedNetworkFinite.isolatedSupCount
