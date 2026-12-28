import Std
/-! Narrow arithmetic/finite shifted-charge and comparison kernels. -/
namespace Bgs.NativeAdaptiveDisplacementPhaseSignedFinite

/-- The comparison frequency vanishes exactly at the reference harmonic. -/
theorem shiftedCharge (k s : Int) : k-s=0 ↔ s=k := by omega

/-- Fourier difference at the matching reference harmonic is zero. -/
theorem matchedMode (observed reference centered : Int)
    (h : observed=reference) (hc : centered=observed-reference) :
    centered=0 := by omega

/-- The weighted signed bin comparison charges a mismatch at most twice. -/
theorem signedTableBudget (total oldToSmooth smoothCompare smoothToRef
    mismatch fourier reference : Nat)
    (h : total≤oldToSmooth+smoothCompare+smoothToRef)
    (h1 : oldToSmooth≤2*mismatch) (h2 : smoothCompare≤fourier)
    (h3 : smoothToRef≤reference) :
    total≤2*mismatch+fourier+reference := by omega

/-- Multiplication by a bounded mask preserves the variation majorant
in its finite nonnegative arithmetic kernel. -/
theorem boundedMask (a b : Nat) (h : a≤1) : a*b≤b := by
    simpa using Nat.mul_le_mul_right b h

end Bgs.NativeAdaptiveDisplacementPhaseSignedFinite
#print axioms Bgs.NativeAdaptiveDisplacementPhaseSignedFinite.shiftedCharge
#print axioms Bgs.NativeAdaptiveDisplacementPhaseSignedFinite.matchedMode
#print axioms Bgs.NativeAdaptiveDisplacementPhaseSignedFinite.signedTableBudget
#print axioms Bgs.NativeAdaptiveDisplacementPhaseSignedFinite.boundedMask
