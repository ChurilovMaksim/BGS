import Lean
namespace Bgs.NativeAllAlignmentsFullMarkerLanguageDistinctPairDeletionFinite
/-! Finite cyclic marker geometry, tiling count and exponent controls. -/
theorem nonoverlapMarker (a b r : Nat) (h1 : a<b) (h2 : b<a+r) :
    1≤b-a ∧ b-a<r := by omega
theorem tilingAtLeastTwo (m r j : Nat) (hr : 0<r) (h : 2*r≤m) (ht : m=r*j) :
    2≤j := by
  by_cases hn : 2≤j
  · exact hn
  · have hj : j=0 ∨ j=1 := by omega
    rcases hj with hj|hj <;> simp [hj] at ht <;> omega

theorem pairExponent (A D : Nat) (h : A+4<D) : A<D-4 := by omega
end Bgs.NativeAllAlignmentsFullMarkerLanguageDistinctPairDeletionFinite
#print axioms Bgs.NativeAllAlignmentsFullMarkerLanguageDistinctPairDeletionFinite.nonoverlapMarker
#print axioms Bgs.NativeAllAlignmentsFullMarkerLanguageDistinctPairDeletionFinite.tilingAtLeastTwo
