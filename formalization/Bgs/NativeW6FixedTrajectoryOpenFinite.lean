import Lean

/-! Scoped finite algebra of the actual damping estimate and full signed low-shore pair resolution.
The microlocal frame, quantum propagation and asymptotic W6 trace bound are
separate analytic results. -/
namespace Bgs.NativeW6FixedTrajectoryOpenFinite

theorem dampingLossIdentity (t x y : Rat) :
    1-((1-t+x*t)^2+(y*t)^2) =
      2*(1-x)*t - ((1-x)^2+y^2)*t^2 := by grind

theorem radialAmplitudeBound (t r : Rat) (ht : 0 ≤ t ∧ t≤1) (hr : 0 ≤ r ∧ r≤1) :
    0 ≤ 1-(1-r)*t ∧ 1-(1-r)*t≤1 := by
  have h := Rat.mul_nonneg (show 0≤1-r by grind) ht.1
  have h' := Rat.mul_le_mul_of_nonneg_left ht.2 (show 0≤1-r by grind)
  grind

theorem squaredRadialLoss (a : Rat) (ha : 0≤a ∧ a≤1) :
    1-(1-a)^2≥a := by
  have h := Rat.mul_le_mul_of_nonneg_left ha.2 ha.1
  grind

theorem localLossTelescope (u v w z : Rat) :
    (u-v)+(v-w)+(w-z)=u-z := by grind

theorem fullPairSplit (p q a b : Rat) :
    p*p+q*q-((p-a)*(p-a)+(q-b)*(q-b)) =
      2*(p*a+q*b)-(a*a+b*b) := by grind

theorem shoreProbability (u v : Rat) :
    u*v+u*(1-v)+(1-u)*v = 1-(1-u)*(1-v) := by grind

theorem twoDimensionalWeightExponent (d a sigma : Int) :
    2*d-4*d+(2*a-d)+(2*sigma+2*(d-a)) = 2*sigma-d := by omega

end Bgs.NativeW6FixedTrajectoryOpenFinite
