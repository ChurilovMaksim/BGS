import Lean

namespace Bgs.LegacyAuditDyadicGuard

/-- Rational Schur budget: 24/256 + 1/100 < 1/8.
    Denominator 25600 is positive; this is its exact integer form. -/
theorem cleanStepMargin : (24 : Nat) * 100 + 256 < 3200 := by decide

/-- The explicit far-block prefactor in the zero-deck estimate. -/
theorem farBlockConstant :
    (384 : Nat)^4 * 10^8 * 15000 * 2 * 23000^9 < 10^63 := by decide

/-- Polynomial factor for the tail, after the real-variable maximum is located. -/
theorem tailPolynomialMargin : (80 : Nat)^4 < 10^8 := by decide

/-- For every pair of nonnegative block levels, cross-type exponent loss
    is at least eight. This is only the weight-ratio integer exponent. -/
theorem crossTypeExponent (k j : Nat) : 8 ≤ 4 * (k + 1) + 4 * (j + 1) := by omega

/-- Stable-to-stable decrease or unstable-to-unstable increase by at least
    two block levels gives at least eight units in the weight exponent. -/
theorem sameTypeExponent (k j : Nat) (h : k + 2 ≤ j) :
    4 * (k + 1) + 8 ≤ 4 * (j + 1) := by omega

end Bgs.LegacyAuditDyadicGuard

#print axioms Bgs.LegacyAuditDyadicGuard.cleanStepMargin
#print axioms Bgs.LegacyAuditDyadicGuard.farBlockConstant
#print axioms Bgs.LegacyAuditDyadicGuard.tailPolynomialMargin
#print axioms Bgs.LegacyAuditDyadicGuard.crossTypeExponent
#print axioms Bgs.LegacyAuditDyadicGuard.sameTypeExponent
