import Lean

/-!
Finite algebra of the monitored-return comparison. No projection,
unitarity, analytic series, norm estimate or asymptotic is formalized.
-/
namespace Bgs.NativePinnedMonitoredStabilityGuard

variable {R : Type u} [Lean.Grind.Ring R]

/-- Without a scalar hypothesis the only defect is the commutator
of z and V, in the indicated order and on the left of Q U. -/
theorem defect (U V Q z FU FV : R)
    (hV : (1 - z*V*Q)*FV = V) (hU : FU*(1 - z*Q*U) = U) :
    (1 - z*V*Q)*(FV - FU)*(1 - z*Q*U) = V - U + (z*V - V*z)*Q*U := by
  calc
    _ = ((1 - z*V*Q)*FV)*(1 - z*Q*U) -
        (1 - z*V*Q)*(FU*(1 - z*Q*U)) := by grind
    _ = _ := by rw [hV, hU]; grind

/-- Only zV = Vz is required. Neither denominator is inverted. -/
theorem comparison (U V Q z FU FV : R)
    (hV : (1 - z*V*Q)*FV = V) (hU : FU*(1 - z*Q*U) = U)
    (hz : z*V = V*z) :
    (1 - z*V*Q)*(FV - FU)*(1 - z*Q*U) = V - U := by
  rw [defect U V Q z FU FV hV hU, hz]
  grind

/-- Inverting the two outside factors requires only a left inverse
of the V factor and a right inverse of the U factor. -/
theorem difference (U V Q z FU FV L R' : R)
    (hV : (1 - z*V*Q)*FV = V) (hU : FU*(1 - z*Q*U) = U)
    (hz : z*V = V*z)
    (hl : L*(1 - z*V*Q) = 1) (hr : (1 - z*Q*U)*R' = 1) :
    FV - FU = L*(V - U)*R' := by
  calc
    _ = (L*(1 - z*V*Q))*(FV - FU)*((1 - z*Q*U)*R') := by rw [hl, hr]; grind
    _ = L*((1 - z*V*Q)*(FV - FU)*(1 - z*Q*U))*R' := by
      simp only [Lean.Grind.Semiring.mul_assoc]
    _ = _ := by rw [comparison U V Q z FU FV hV hU hz]

end Bgs.NativePinnedMonitoredStabilityGuard
