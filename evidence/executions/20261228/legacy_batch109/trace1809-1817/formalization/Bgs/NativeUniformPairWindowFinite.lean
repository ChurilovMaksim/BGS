import Std
/-! Finite exact repeated squared-triangle and Lipschitz shift bounds.
True unitary identities and sine taper analytic estimates are separate. -/
namespace Bgs.NativeUniformPairWindowFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def sq (n:Nat) := n*n
theorem doubledSquare : (List.range 40).all (fun a =>
  (List.range 40).all (fun b => sq (a+b) ≤ 2*(sq a+sq b))) = true := by decide
-- For a linear integer row with unit step, exact total shifted variation is k(J-k).
def shiftVariation (J k:Nat):Nat := ((List.range (J-k)).map (fun i => (i+k)-i)).sum
theorem variationFinite : (List.range 48).all (fun J =>
  (List.range J).all (fun k => shiftVariation J k == k*(J-k))) = true := by decide
#print axioms doubledSquare
#print axioms variationFinite
end Bgs.NativeUniformPairWindowFinite
