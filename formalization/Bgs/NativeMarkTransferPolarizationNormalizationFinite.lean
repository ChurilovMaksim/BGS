import Lean

/-! Finite algebraic checks of affine fixed point and root normalization.
Flat trace regularization, quantum norm and nonlinear W6 transfer are
analytic (the last is not asserted). -/
namespace Bgs.NativeMarkTransferPolarizationNormalizationFinite

theorem affineFixed (z B inv : Rat) (h : z*(1-inv) = -B) : z=inv*z-B := by grind

theorem phaseDifference (A B z inv : Rat) (h : z=inv*z-B) :
    (1-inv)*(A*z*inv-A*B/2)=-(A*B/2)*(1+inv) := by grind

theorem rootNormalization (m k b : Rat) : m*(k*b)=k*(m*b) := by grind

theorem energyNormalization (m k b : Rat) : (m*(k*b))*(m*(k*b))=(k*(m*b))*(k*(m*b)) := by grind

end Bgs.NativeMarkTransferPolarizationNormalizationFinite
