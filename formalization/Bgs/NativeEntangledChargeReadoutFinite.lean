import Std
namespace BGS.NativeEntangledChargeReadoutFinite
/-- Surplus output classes are bounded by the omitted input count, even when
the decoder is not surjective or the detector uses fewer than K outcomes. -/
theorem surplusBound (K outputs img : Nat) (h : outputs ≤ K) :
    outputs-img ≤ K-img := by omega
/-- The probability of missed inputs controls their number at a lower mass floor. -/
theorem rareMissedInput (m lower e discarded : Nat)
    (h : m*lower≤discarded) (h' : discarded≤e) : m*lower≤e := by omega
/-- Overloaded decoder groups carry at most C times the missed probability,
with integer numerators under one common prior denominator. -/
theorem discardRepresentatives (m minp maxp c err : Nat)
    (hg : maxp≤c*minp) (he : m*minp≤err) : m*maxp≤c*err := by
  calc m*maxp ≤ m*(c*minp) := Nat.mul_le_mul_left m hg
       _ = c*(m*minp) := by ac_rfl
       _ ≤ c*err := Nat.mul_le_mul_left c he
/-- Two directional errors below the selected matching's missing mass. -/
theorem totalMissed (a b miss : Nat) (ha : a≤miss) (hb : b≤miss) :
    a+b≤2*miss := by omega
theorem oneWayRatio (e rev c : Nat) (h : rev≤e+c*e) :
    e+rev ≤ (2+c)*e := by rw [Nat.add_mul]; omega
theorem uniformDecoder (e rev : Nat) (h : rev≤2*e) : e+rev≤3*e := by omega
/-- Positive part budget when lost error-amplitude is at most half the reference. -/
theorem rootRiskHalf (actual loss ref : Nat) (h : ref≤actual+loss) (hl : 2*loss≤ref) :
    ref≤2*actual := by omega
theorem traceScalarHellinger (r k : Nat) :
    k*k ≤ k*(2*r+k) := Nat.mul_le_mul_left k (by omega)
end BGS.NativeEntangledChargeReadoutFinite
