import Lean

/-! Finite rational normalizations, CRT divisibility and exponent identities. The
41-adic limiting process, coupled spectral matching, and analytic transfer are not
Lean-formalized here. -/
namespace Bgs.NativeBareAllFixedLocalFactorialWindowFinite

theorem toothSpacingIntensity : (8 : Nat)*41*5 = 41*40 := by decide

theorem pairAtZero : (64:Nat)*(41*42)*25 - 8*41*40*25 = 37*41*40^2 := by decide

theorem pairUnrestrictedCoefficient : (64:Nat)*(41*42)*25 = 42*41*40^2 := by decide

theorem oneSpacingVoid : (41:Nat)-5=36 := by decide

theorem clockSizeRecurrence (T N : Nat) (h : 8*T=N-1) (hN: N≥1) : 8*(41*T+5)=41*N-1 := by omega

theorem exponentMidpoint (x k : Rat) (h : x>k) : k < (x+k)/2 ∧ (x+k)/2 < x := by grind

theorem sourceThresholdMonotone (p q s k : Rat) (hp : p≥q) (hs : s+1-k>0)
    (hq : q*(s+1-k)≥k*(s-1)+1) : p*(s+1-k)≥k*(s-1)+1 := by
  have hm : q*(s+1-k)≤p*(s+1-k) := Rat.mul_le_mul_of_nonneg_right hp (by grind)
  exact Rat.le_trans hq hm

end Bgs.NativeBareAllFixedLocalFactorialWindowFinite
#print axioms Bgs.NativeBareAllFixedLocalFactorialWindowFinite.toothSpacingIntensity
#print axioms Bgs.NativeBareAllFixedLocalFactorialWindowFinite.pairAtZero
#print axioms Bgs.NativeBareAllFixedLocalFactorialWindowFinite.pairUnrestrictedCoefficient
#print axioms Bgs.NativeBareAllFixedLocalFactorialWindowFinite.oneSpacingVoid
#print axioms Bgs.NativeBareAllFixedLocalFactorialWindowFinite.clockSizeRecurrence
#print axioms Bgs.NativeBareAllFixedLocalFactorialWindowFinite.exponentMidpoint
#print axioms Bgs.NativeBareAllFixedLocalFactorialWindowFinite.sourceThresholdMonotone
