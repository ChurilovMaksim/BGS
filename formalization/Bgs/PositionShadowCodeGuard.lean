import Lean.Elab.Tactic.Omega

namespace Bgs.PositionShadowCode

/-- The first coordinate of the planar winding recurrence, as an integer identity. -/
theorem digitIdentity (x p y r z u v U : Int)
    (h₁ : y=3*x-4*p+u) (h₂ : r= -2*x+3*p+v)
    (h₃ : z=3*y-4*r+U) : 6*y-x-z = 3*u+4*v-U := by omega

/-- Inclusive lower and strict upper endpoints suffice even at exact half ties. -/
theorem strictFirstDigit (D q Q p u : Int)
    (hq : -D≤2*q ∧ 2*q<D) (hQ : -D≤2*Q ∧ 2*Q<D)
    (hp : -D≤2*p ∧ 2*p<D) (h :D*u=Q-3*q+4*p) :
    -4*D < D*u ∧ D*u < 4*D := by omega

/-- At a zero position digit the integral wrap vector is zero iff the four-state
register is zero; the neighboring register agrees in zero/nonzero class. -/
theorem monochromaticZeroEdge (u v U : Int) (h : 3*u+4*v-U=0)
    (hu : -4<u ∧ u<4) (hU : -4<U ∧ U<4) :
    (u%4=0 ↔ U%4=0) ∧ (u%4=0 ↔ u=0 ∧ v=0) := by omega

/-- Equal adjacent symbols act trivially on every sheet of the register. -/
theorem equalPair (k v : Int) : (3*(3*k-v)-v)%4=k%4 := by omega

/-- Linear cyclic gluing uses one edge on either side of every position digit. -/
theorem supportTouches (w u v U : Int) (h : w=3*u+4*v-U) (hw : w≠0) :
    u≠0 ∨ v≠0 ∨ U≠0 := by omega

end Bgs.PositionShadowCode

#print axioms Bgs.PositionShadowCode.digitIdentity
#print axioms Bgs.PositionShadowCode.strictFirstDigit
#print axioms Bgs.PositionShadowCode.monochromaticZeroEdge
#print axioms Bgs.PositionShadowCode.equalPair
#print axioms Bgs.PositionShadowCode.supportTouches
