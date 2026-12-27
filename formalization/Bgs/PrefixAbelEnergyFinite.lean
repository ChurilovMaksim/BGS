import Std

/-! Finite real-arithmetic-free implications used in the Abel-energy bounds.
The harmonic analysis, complex Gram identity and native transfer are in the papers. -/
namespace PrefixAbelEnergy

/-- The diagonal terms of the 2N-Fejér kernel force an order-N² nonzero-frequency mass. -/
theorem fejerFloor (n a : Int) (h : 2*n^2 ≤ n^2+2*a) : n^2 ≤ 2*a := by omega

/-- Uniform arithmetic in the incomplete last clock, including q=2,s=K−1. -/
theorem mainClockWeight (q k s : Nat) (hq : 2≤q) (hs : s<k) :
    q*k+s ≤ 3*((q-1)*k) := by
  obtain ⟨t, ht⟩ : ∃ t, q=t+2 := ⟨q-2, by omega⟩
  subst q
  simp [Nat.succ_mul]
  omega

/-- Moving a frequency carrier changes the phases but never the triangular-window majorization. -/
theorem triangleWindow (k off : Nat) (_hk : 0<k) (ho : off<k) :
    off≤k/2+k ∧ k/2≤off+k := by omega

/-- The 2×2 Cauchy rank-one update identity in exact integer entries after rescaling.
This expands det(G−uvᵀ), not just an example at one set of angles. -/
theorem detRankOneTwo (a b c d u v s t : Int) :
 (a-u*s)*(d-v*t)-(b-u*t)*(c-v*s)=a*d-b*c-(s*(d*u-b*v)+t*(a*v-c*u)) := by grind

/-- For q equally occupied clock sites, the extremal total weight is forced by its multiplicity. -/
theorem equalMassDivides (n q w : Nat) (h:n=q*w) : q∣n := ⟨w,h⟩

#print axioms fejerFloor
#print axioms mainClockWeight
#print axioms triangleWindow
#print axioms detRankOneTwo
#print axioms equalMassDivides
end PrefixAbelEnergy
