import Lean

/-! Finite marker compatibility geometry and integer entropy margin controls. -/
namespace Bgs.NativeFullEntropyRepeatedMarkerItinerarySignedDeletionFinite

theorem markerOverlapInside (a b r : Nat) (h1 : a<b) (h2 : b<a+r) :
    1≤b-a ∧ b-a<r := by omega

theorem wrappedMarkerOverlapInside (a b m r : Nat) (h1 : a<b+m) (h2 : b+m<a+r) :
    1≤b+m-a ∧ b+m-a<r := by omega

theorem touchingMarkerDisjoint (a b r : Nat) (h : a+r≤b) :
    ∀ j : Nat, j<r → a+j<b := by omega

theorem fourfoldRateMargin : (4 : Nat)*32>100 := by decide

theorem multiplicityExponent (k sigma h : Nat) (hs : h<k*sigma) :
    0<k*sigma-h := by omega

end Bgs.NativeFullEntropyRepeatedMarkerItinerarySignedDeletionFinite
#print axioms Bgs.NativeFullEntropyRepeatedMarkerItinerarySignedDeletionFinite.markerOverlapInside
#print axioms Bgs.NativeFullEntropyRepeatedMarkerItinerarySignedDeletionFinite.wrappedMarkerOverlapInside
#print axioms Bgs.NativeFullEntropyRepeatedMarkerItinerarySignedDeletionFinite.fourfoldRateMargin
