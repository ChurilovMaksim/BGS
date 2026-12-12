import Mathlib

/-!
Finite algebra behind the deck action of the bare inverse map.
Coordinates of the lifts are kept in a general commutative ring.
The integer-lattice hypothesis is used only in the last corollary.
This file does not assert an analytic equidistribution theorem.
-/

set_option autoImplicit false

namespace Bgs.NativeDensePhaseActionGuard

def twiceAction {R : Type*} [CommRing R] (q p vq vp : R) : R :=
  -q * vp + p * vq + vq * vp

theorem twiceAction_discrepancy {R : Type*} [CommRing R]
    (q p vq vp wq wp : R) :
    twiceAction q p vq vp + twiceAction (q + vq) (p + vp) wq wp -
      twiceAction q p (vq + wq) (vp + wp) = -2 * vq * wp := by
  unfold twiceAction
  ring

theorem twiceAction_inverse_covariance {R : Type*} [CommRing R]
    (q p vq vp : R) :
    twiceAction (3*q - 4*p) (3*p - 2*q) (3*vq - 4*vp) (3*vp - 2*vq) -
      twiceAction q p vq vp = 2 * (-3*vq^2 + 8*vq*vp - 6*vp^2) := by
  unfold twiceAction
  ring

theorem covariance_integral (q p : ℚ) (vq vp : ℤ) :
    ∃ z : ℤ,
      (twiceAction (3*q - 4*p) (3*p - 2*q)
        (3*(vq : ℚ) - 4*(vp : ℚ)) (3*(vp : ℚ) - 2*(vq : ℚ)) -
        twiceAction q p (vq : ℚ) (vp : ℚ)) / 2 = (z : ℚ) := by
  refine ⟨-3*vq^2 + 8*vq*vp - 6*vp^2, ?_⟩
  rw [twiceAction_inverse_covariance]
  push_cast
  ring

end Bgs.NativeDensePhaseActionGuard

#print axioms Bgs.NativeDensePhaseActionGuard.twiceAction_discrepancy
#print axioms Bgs.NativeDensePhaseActionGuard.twiceAction_inverse_covariance
#print axioms Bgs.NativeDensePhaseActionGuard.covariance_integral
