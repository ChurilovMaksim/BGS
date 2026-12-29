import Lean

/-! Finite count splits and pair exponent arithmetic; not analytic dynamics. -/
namespace Bgs.NativeSharedMarkerItineraryDistinctOrbitPairSignedDeletionFinite

theorem totalSplit (k a b : Nat) (hk : 2≤k) (ha : 1≤a) (hb : 1≤b) (h : k≤a+b) :
    ∃ j : Nat, 1≤j ∧ j<k ∧ j≤a ∧ k-j≤b := by
  refine ⟨min a (k-1), ?_, ?_, ?_, ?_⟩ <;> omega

theorem splitIntersection (a b k : Nat) (h : a≤b) : k≤b+(k-a) := by omega

theorem pairRateMargin (k1 k2 sigma h : Nat) (hs : h<(k1+k2)*sigma) :
    0<(k1+k2)*sigma-h := by omega

end Bgs.NativeSharedMarkerItineraryDistinctOrbitPairSignedDeletionFinite
#print axioms Bgs.NativeSharedMarkerItineraryDistinctOrbitPairSignedDeletionFinite.totalSplit
#print axioms Bgs.NativeSharedMarkerItineraryDistinctOrbitPairSignedDeletionFinite.splitIntersection
