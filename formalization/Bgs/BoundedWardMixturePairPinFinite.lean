import Lean

/-! Scoped finite scalar kernels for the bounded-residual mixture/pin argument.
No subsequential weak convergence, ergodic PV theorem, DLR theorem, strict
analytic convexity of the sine structure factor, or actual native bound is formalized. -/
namespace Bgs.BoundedWardMixturePairPinFinite

theorem densityReservoirBalance (S chi a b c T : Rat) (hT : T=a+b+c) :
  T*chi*S-chi*S*a-chi*S*b-chi*S*c=0 := by grind

theorem localizedReciprocalCorrection (z f s l : Rat) :
  f*(z-2*s*l)=f*z-2*f*s*l := by grind

theorem twoPointMixtureVariance (p x y : Rat) :
 p*x*x+(1-p)*y*y-(p*x+(1-p)*y)*(p*x+(1-p)*y)=p*(1-p)*(x-y)*(x-y) := by grind

theorem meanOneQuadraticDefect (m q : Rat) (h : m=1) : q-2*m+1=q-1 := by grind

theorem positiveCountSquare (c count density : Rat) (hc : 0≤c) (hn : 0≤count) (hd : c*count≤density) :
 (c*count)*(c*count)≤density*density := by
  have h0 := Rat.mul_nonneg hc hn
  have h1 := Rat.mul_le_mul_of_nonneg_right hd h0
  have h2 := Rat.mul_le_mul_of_nonneg_left hd (show 0≤density by grind)
  grind

theorem firstMomentTail (x K : Rat) (hx : 0≤x) (hK : K≤x) : K*x≤x*x :=
  Rat.mul_le_mul_of_nonneg_right hK hx

theorem pinChain (a b c d : Rat) (h1 : a≤b) (h2 : b≤c) (h3 : c≤d) (h4 : d≤a) : a=b ∧ b=c ∧ c=d := by grind

end Bgs.BoundedWardMixturePairPinFinite
#print axioms Bgs.BoundedWardMixturePairPinFinite.densityReservoirBalance
#print axioms Bgs.BoundedWardMixturePairPinFinite.localizedReciprocalCorrection
#print axioms Bgs.BoundedWardMixturePairPinFinite.twoPointMixtureVariance
#print axioms Bgs.BoundedWardMixturePairPinFinite.meanOneQuadraticDefect
#print axioms Bgs.BoundedWardMixturePairPinFinite.positiveCountSquare
#print axioms Bgs.BoundedWardMixturePairPinFinite.firstMomentTail
#print axioms Bgs.BoundedWardMixturePairPinFinite.pinChain
