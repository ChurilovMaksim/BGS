import Lean

/-! Exact finite signed row checks and parity arithmetic only.
The infinite orbit-product, complex Cauchy bound and asymptotic window estimates
remain analytic. -/
namespace Bgs.NativeUltrashortSignedEvenPoissonFinite

theorem quadraticCancellation (s : Int) :
    (-2 * s) + (2 * s) = 0 := by omega

theorem quarticCancellation (s : Int) :
    12 * (s*s) - 24 * (s*s) + 12 * (s*s) = 0 := by omega

theorem sixthCancellation (s : Int) :
    -120 * s + 360 * s - 360 * s + 120 * s = 0 := by omega

theorem evenCardinality (k : Nat) : (2*k) % 2 = 0 := by omega

theorem oddCardinalityExcluded (k h : Nat) : 2*k ≠ 2*h+1 := by omega

theorem evenSupportBound (k h : Nat) (hh : h ≤ k) :
    2*h ≤ 2*k := by omega

end Bgs.NativeUltrashortSignedEvenPoissonFinite
#print axioms Bgs.NativeUltrashortSignedEvenPoissonFinite.quadraticCancellation
#print axioms Bgs.NativeUltrashortSignedEvenPoissonFinite.quarticCancellation
#print axioms Bgs.NativeUltrashortSignedEvenPoissonFinite.evenSupportBound
