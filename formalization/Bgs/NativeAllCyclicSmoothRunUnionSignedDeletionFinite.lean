import Lean

/-! Finite cyclic compatible-start index geometry and block count arithmetic.
No analytic graph trace or asymptotic operator estimate is formalized. -/
namespace Bgs.NativeAllCyclicSmoothRunUnionSignedDeletionFinite

theorem nearbyStartPredecessorInside (a b r : Nat) (h1 : a<b) (h2 : b≤a+r) :
    a≤b-1 ∧ b-1<a+r := by omega

theorem nearbyWrappedStartPredecessorInside (a b m r : Nat)
    (h1 : a<b+m) (h2 : b+m≤a+r) :
    a≤b+m-1 ∧ b+m-1<a+r := by omega

theorem fullCyclePredecessorInside (a m : Nat) (h : 0<m) :
    a≤a+m-1 ∧ a+m-1<a+m := by omega

theorem compatibleBlockDisjoint (a b r : Nat) (h1 : 0<a) (h2 : a+r<b) :
    a+r-1<b-1 := by omega

theorem traceExponentMargin (D A : Nat) (h : D>A+2) : D-2>A := by omega

end Bgs.NativeAllCyclicSmoothRunUnionSignedDeletionFinite
#print axioms Bgs.NativeAllCyclicSmoothRunUnionSignedDeletionFinite.nearbyStartPredecessorInside
#print axioms Bgs.NativeAllCyclicSmoothRunUnionSignedDeletionFinite.nearbyWrappedStartPredecessorInside
#print axioms Bgs.NativeAllCyclicSmoothRunUnionSignedDeletionFinite.fullCyclePredecessorInside
