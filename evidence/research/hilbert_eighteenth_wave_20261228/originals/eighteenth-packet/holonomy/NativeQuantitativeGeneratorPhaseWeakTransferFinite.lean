import Std
/-! Exact finite arithmetic of the moving-commutant duality budget and
logarithmic exponent/rank cutoff. No formalization of native TRACE1380,
the spectral theorem, or point-process stability. -/
namespace Bgs.NativeQuantitativeGeneratorPhaseWeakTransferFinite

/-- Two terms in a uniform projection budget remain additive. -/
theorem projectionDualBudget (x y z a b : Rat)
    (hx : x≤y+z) (hy : y≤a) (hz : z≤b) : x≤a+b := by grind

/-- Counting a spectral cutoff through positive mass in a finite
cleared-integer budget. -/
theorem cutoffRank (k threshold total : Nat)
    (h : k*threshold≤total) : threshold*k≤total := by
  simpa [Nat.mul_comm] using h

/-- The isotropic and deterministic logarithmic exponents in a concrete
subcritical sample, cleared by denominator 24. -/
theorem logBudget :
    (8-12 : Int)<0 ∧ (8-9 : Int)<0 ∧ (18-24 : Int)<0 := by decide

end Bgs.NativeQuantitativeGeneratorPhaseWeakTransferFinite
#print axioms Bgs.NativeQuantitativeGeneratorPhaseWeakTransferFinite.projectionDualBudget
#print axioms Bgs.NativeQuantitativeGeneratorPhaseWeakTransferFinite.cutoffRank
#print axioms Bgs.NativeQuantitativeGeneratorPhaseWeakTransferFinite.logBudget
