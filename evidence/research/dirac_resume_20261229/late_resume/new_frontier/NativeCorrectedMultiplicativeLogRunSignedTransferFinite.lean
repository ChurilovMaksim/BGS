import Lean

/-! Finite index/arithmetic kernel of chronological first/last crossing.
The analytic transfer, operator bounds, and orbit trace are not formalized. -/
namespace Bgs.NativeCorrectedMultiplicativeLogRunSignedTransferFinite

theorem longOneCrossingInterval (t i j k : Nat) (h : i+j+k+2=3*t+2) :
    t ≤ i ∨ t ≤ j ∨ t ≤ k := by omega

theorem longComplementOrBand (t i j : Nat) (h : i+j+2≤3*t+2) :
    t≤i ∨ t≤j ∨ t≤(3*t+2-i-j-2) := by omega

theorem markVacuumReset (c : Int) : c-c=0 := by omega

theorem scaleExponentMargin : (200 : Nat)-4*1-1 > 50 := by decide

theorem cyclicDeterminantMargin : (22 : Nat)*583 < 58*223 := by decide

end Bgs.NativeCorrectedMultiplicativeLogRunSignedTransferFinite
#print axioms Bgs.NativeCorrectedMultiplicativeLogRunSignedTransferFinite.longOneCrossingInterval
#print axioms Bgs.NativeCorrectedMultiplicativeLogRunSignedTransferFinite.longComplementOrBand
#print axioms Bgs.NativeCorrectedMultiplicativeLogRunSignedTransferFinite.markVacuumReset
