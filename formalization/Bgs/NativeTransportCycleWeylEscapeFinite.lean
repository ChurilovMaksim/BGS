import Lean

/-! Integer-scaled finite algebra kernels for winding cycle bounds.
The matching, principal logarithm, Weyl and Egorov arguments are analytic. -/
namespace Bgs.NativeTransportCycleWeylEscapeFinite

theorem windingNotNegative (N B W E : Int) (_hN : 0 < N)
    (hB : 0 < B) (hE : E < N) (herr : max (W-B) (B-W) ≤ E)
    (hnegative : W ≤ -N) : False := by omega

theorem integerLatticeResidual (N W E : Int) (_hN : 0 < N)
    (hE : E < N) (herr : max W (-W) ≤ E)
    (hlattice : W = 0 ∨ W ≤ -N ∨ N ≤ W) : W = 0 := by omega

theorem zeroWindingBudget (B E : Int) (hB : 0 ≤ B)
    (herr : max (-B) B ≤ E) : B ≤ E := by omega

theorem positiveWindingLengthBound (N B W E : Int)
    (hw : N ≤ W) (herr : max (W-B) (B-W) ≤ E) :
    N-E ≤ B := by omega

theorem noPositiveWindingFixedShortCycle (N B W E K : Int)
    (hw : N ≤ W) (herr : max (W-B) (B-W) ≤ E)
    (hshort : B ≤ K) (hgap : K < N-E) : False := by omega

end Bgs.NativeTransportCycleWeylEscapeFinite

#print axioms Bgs.NativeTransportCycleWeylEscapeFinite.windingNotNegative
#print axioms Bgs.NativeTransportCycleWeylEscapeFinite.integerLatticeResidual
#print axioms Bgs.NativeTransportCycleWeylEscapeFinite.zeroWindingBudget
#print axioms Bgs.NativeTransportCycleWeylEscapeFinite.positiveWindingLengthBound
#print axioms Bgs.NativeTransportCycleWeylEscapeFinite.noPositiveWindingFixedShortCycle
