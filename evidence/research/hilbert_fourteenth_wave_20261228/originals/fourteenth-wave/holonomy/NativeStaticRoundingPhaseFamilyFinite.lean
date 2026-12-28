import Std
/-! Exact arithmetic of the stationary subtraction, simple-spectrum detuning,
and normalized finite-distance budgets. This is not a formalization of the
static transfer, stochastic Dirichlet inequality or asymptotic gap. -/
namespace Bgs.NativeStaticRoundingPhaseFamilyFinite

/-- After clearing denominators the canonical single-clock lower bound minus
the exact limiting stationary contribution has numerator forty. -/
theorem stationaryPedestal : (3*16-8 : Nat)=40 := by decide

/-- Distinct labels at a common root receive different positive integer shifts. -/
theorem jitterSeparates (a b : Nat) (h : a<b) : 2*a<2*b := by omega

/-- The extra phase jitter budget, once multiplied by the selected clock,
is at most a fixed numerator times N. -/
theorem jitterClockBudget (n : Nat) : 2*(3*n/2)≤3*n := by omega

/-- Distance-to-scalar comparison in a finite exact rational grid:
the unit scalar squared-distance numerator is at most twice the complex
scalar squared-distance numerator, with common denominator 100. -/
theorem unitScalarDistanceGrid : ∀ b : Fin 11,
    20*(10-b.val) ≤ 2*(100-b.val*b.val) := by decide

/-- The remaining static perturbation budget is linear in its factor errors. -/
theorem squarePerturbationBudget (q s a b : Nat) (hq : q≤2*s)
    (ha : a≤q) (hb : b≤q) : a+b≤4*s := by omega

end Bgs.NativeStaticRoundingPhaseFamilyFinite
#print axioms Bgs.NativeStaticRoundingPhaseFamilyFinite.stationaryPedestal
#print axioms Bgs.NativeStaticRoundingPhaseFamilyFinite.jitterSeparates
#print axioms Bgs.NativeStaticRoundingPhaseFamilyFinite.jitterClockBudget
#print axioms Bgs.NativeStaticRoundingPhaseFamilyFinite.unitScalarDistanceGrid
#print axioms Bgs.NativeStaticRoundingPhaseFamilyFinite.squarePerturbationBudget
