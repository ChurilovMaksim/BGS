import Lean

/-! Finite scale margins and exact cyclic inclusion-exclusion arithmetic.
The real-packet bound, analytic Riesz calculus, and orbit trace are not formalized. -/
namespace Bgs.NativeOriginalCorrectedW6SmoothLogRunSignedDeletionFinite

theorem gevreyDisplacementMargin : (5 : Nat) - 2 * (10 - 9) = 3 := by decide

theorem gevreyRootCountMargin : (2 : Nat)*9 > 10 := by decide

theorem complementaryConvolutionMargin : (4 : Nat)^2*6 < 10^2 := by decide

theorem longOneCrossingInterval (t i j k : Nat) (h : i+j+k+2=3*t+2) :
    t ≤ i ∨ t ≤ j ∨ t ≤ k := by omega

theorem smoothStartEnd (a b c d : Int) (h : c=b) :
    a-b-c+d=a-2*b+d := by omega

theorem fourBlockExponent : (4 : Nat)-2=2 := by decide

end Bgs.NativeOriginalCorrectedW6SmoothLogRunSignedDeletionFinite
#print axioms Bgs.NativeOriginalCorrectedW6SmoothLogRunSignedDeletionFinite.gevreyDisplacementMargin
#print axioms Bgs.NativeOriginalCorrectedW6SmoothLogRunSignedDeletionFinite.complementaryConvolutionMargin
#print axioms Bgs.NativeOriginalCorrectedW6SmoothLogRunSignedDeletionFinite.smoothStartEnd
