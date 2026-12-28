import Std
/-! Finite packing and deviation arithmetic only; not a formalization of
native W6 amplitudes, Gibbs tails, or the full spectral problem. -/
namespace Bgs.NativeEqualClockApproximateAffinePartnerFinite

/-- The good-date list remains extensive after deleting the bad dates. -/
theorem retainedDates (h q k : Nat) (hq : 2*h≤q) (hk : k≤h) : h≤q-k := by omega

/-- A fixed center gap dominates the allowed approximate comparison error.
Use denominator-free integer units of a common threshold. -/
theorem opposingDeviations (a b s t z : Int) (hg : 8*z≤b-a)
    (he : -z≤s-t ∧ s-t≤z) (hm : a+b≤2*s) : 3*z≤t-a := by omega

/-- Unknown bad-date cell multiplicity is multiplicative when one more
bad date is admitted. -/
theorem cellMultiplicity (k n : Nat) : k^(n+1)=k^n*k := by rw [Nat.pow_succ]

/-- Fixed fiber and tail counts are multiplied, not treated as independent. -/
theorem fiberTailBudget (a b A B : Nat) (ha : a≤A) (hb : b≤B) : a*b≤A*B := Nat.mul_le_mul ha hb
end Bgs.NativeEqualClockApproximateAffinePartnerFinite
#print axioms Bgs.NativeEqualClockApproximateAffinePartnerFinite.retainedDates
#print axioms Bgs.NativeEqualClockApproximateAffinePartnerFinite.opposingDeviations
#print axioms Bgs.NativeEqualClockApproximateAffinePartnerFinite.cellMultiplicity
#print axioms Bgs.NativeEqualClockApproximateAffinePartnerFinite.fiberTailBudget
