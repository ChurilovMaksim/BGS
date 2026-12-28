import Lean

/-! BGS-TRACE-2009: exact constituent identities of the fixed-gap fourth-moment
argument. This does not formalize p-adic stationary phase, spectral inertia
transfer, the asymptotic pair law, or fixed-strength BGS. -/
namespace Bgs.NativeFixedGapFourthMomentFinite

theorem toothSlopeCancellation (A b k rho v d : Int) :
    A*b + k*v*rho - k*(rho*v+d) = A*b - k*d := by grind

theorem quadraticDiscriminantIdentity (A B C x : Int) :
    (2*A*x+B)^2 - 4*A*(A*x^2+B*x+C) = B^2-4*A*C := by grind

def reducedDiscriminant (s a b k w : Int) : Int := s*s-4*a*b*k*w

theorem fixedGapAffineDifference (s a b k w h : Int) :
    reducedDiscriminant s a b k (w+h) - reducedDiscriminant s a b k w =
      -(4*a*b*k)*h := by unfold reducedDiscriminant; grind

-- Scalar density cancellation: the source support fraction cancels the
-- amplified fourth-power factor in the doubly stationary depth.
theorem rareDepthCancellation (s a : Rat) (h : s*a = 1) :
    (s*s)*(a*a) = 1 := by
  calc (s*s)*(a*a) = (s*a)*(s*a) := by grind
       _ = 1 := by rw [h]; grind

theorem interpolationExponent (k alpha : Rat) :
    4*alpha-2+(k-2)*(2*alpha-2/3) = 2*k*alpha - 2*(k+1)/3 := by grind

-- Explicit unit-slope valuation layers; finite diagnostic, not general proof.
def affineZeroCount (modulus period : Nat) : Nat :=
  ((List.range period).filter (fun w => (17+4*w) % modulus == 0)).length

set_option maxRecDepth 8192 in
theorem unitSlopeFiveLayers :
    [affineZeroCount 1 125, affineZeroCount 5 125, affineZeroCount 25 125,
     affineZeroCount 125 125] = [125,25,5,1] := by decide

theorem projectorCounterexampleDensity : (64 : Rat)*5/(41*41) = 320/1681 := by grind

end Bgs.NativeFixedGapFourthMomentFinite
#print axioms Bgs.NativeFixedGapFourthMomentFinite.toothSlopeCancellation
#print axioms Bgs.NativeFixedGapFourthMomentFinite.quadraticDiscriminantIdentity
#print axioms Bgs.NativeFixedGapFourthMomentFinite.fixedGapAffineDifference
#print axioms Bgs.NativeFixedGapFourthMomentFinite.rareDepthCancellation
#print axioms Bgs.NativeFixedGapFourthMomentFinite.interpolationExponent
#print axioms Bgs.NativeFixedGapFourthMomentFinite.unitSlopeFiveLayers
#print axioms Bgs.NativeFixedGapFourthMomentFinite.projectorCounterexampleDensity
