import Std
/-! Exact finite arithmetic of the arrow-count and sparse-chain envelope; no analytic determinant or BGS limit formalized. -/
namespace SparseArrowCycleDefectFinite
/-- Sign flip on just one shore cancels the paired coefficient. -/
theorem oneShoreInvolution (a b : Int) : a*b+(-a)*b=0 := by grind
/-- Pinned target images partition between the two exclusive sets. -/
theorem exclusiveMismatchCount (a b ja jb e : Nat)
 (ha : a≤ja+1) (hb : b≤jb+1) (he : ja+jb≤e) : a+b≤e+2 := by omega
/-- Matched factor removes one pole from each nonempty exclusive direction, including zero cases. -/
theorem noncommonPoleCount (a b ja jb e : Nat)
 (ha : a≤ja+1) (hb : b≤jb+1) (he : ja+jb≤e) : (a-1)+(b-1)≤e := by omega
/-- The two original hook degrees share a surviving small-subgroup hook. -/
theorem restrictedHookBand (t s r e : Nat) (hrt : r≤t) (hrs : r≤s) (ht : t≤r+e) (hs : s≤r+e) :
  t≤s+e ∧ s≤t+e := by omega
/-- Even stable-row defects can involve at most their two additional exposed endpoints. -/
theorem markedVariablePower (l h w : Nat) (H : l+h≤w) : l+3*h≤3*w := by omega
/-- Products of separate endpoint envelopes multiply their K powers additively. -/
theorem markedPowersCombine (K a b : Nat) : K^a*K^b=K^(a+b) := by rw [Nat.pow_add]
end SparseArrowCycleDefectFinite
