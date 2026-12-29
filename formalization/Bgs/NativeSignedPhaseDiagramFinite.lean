import Std
/-! Finite algebra used in the true sign-resolved phase diagram: normalized
Poisson kernel, frozen saddle, rate-side critical point, and sign mass.
Global Parseval, Cauchy, positive saddle and LDP are outside this module. -/
namespace Bgs.NativeSignedPhaseDiagram

theorem poisson_identity (s c : Rat) :
   (1-2*s*c+s*s)- (1-s*s) = -2*(s*c-s*s) := by grind only

theorem denomin_drop (s c : Rat) :
   (1+s)^2-(1+2*s*c+s*s)=2*s*(1-c) := by grind only

theorem left_denomin (s c : Rat) :
   (1+s)^2-(1-2*s*c+s*s)=2*s*(1+c) := by grind only

theorem frozen_discriminant (rho : Rat) :
   (1+rho)^2-4*rho=(1-rho)^2 := by grind only

theorem threshold_difference (x : Int) :
   x^2-4*(x-1)=(x-2)^2 := by grind only

theorem threshold_dominance (x : Int) : 4*(x-1)≤x^2 := by
   have h := Int.sq_nonneg (x-2)
   have id := threshold_difference x
   omega

/-- After clearing t's positive denominator x, x>2 separates the two types. -/
theorem frozen_peak_before_edge (x : Int) (h : 2<x) : 4*(x-1)<x^2 := by
   have hp := Int.mul_pos (show 0<x-2 by omega) (show 0<x-2 by omega)
   have H : 0<(x-2)^2 := by simpa [Int.pow_succ] using hp
   have id := threshold_difference x
   omega

theorem poisson_tail_square (n k : Rat) :
   (n+2+k)^2=(n+2)^2+2*(n+2)*k+k^2 := by grind only

theorem positive_minus_negative (p n t : Int) (h : p-n=t) : p=t+n := by omega

theorem signed_variation (p n t : Int) (h : p-n=t) : p+n=t+2*n := by omega

#print axioms poisson_identity
#print axioms denomin_drop
#print axioms left_denomin
#print axioms frozen_discriminant
#print axioms threshold_difference
#print axioms threshold_dominance
#print axioms frozen_peak_before_edge
#print axioms poisson_tail_square
#print axioms positive_minus_negative
#print axioms signed_variation
end Bgs.NativeSignedPhaseDiagram
