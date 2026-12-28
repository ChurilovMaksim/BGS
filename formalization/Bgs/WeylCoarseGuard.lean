import Std
namespace Bgs.WeylCoarseGuard

-- Coarse phase-space annihilator. This is the exact arithmetic used
-- for the long-return Weyl support, not a phase-cancellation proof.
theorem annihilator (q r x y : Int) (hq : q ≠ 0) :
    (∀ u v : Int, q*r ∣ q*(x*v-y*u)) ↔ r ∣ x ∧ r ∣ y := by
  constructor
  · intro h
    have hx : q*r ∣ q*x := by simpa using h 0 1
    have hy : q*r ∣ q*y := by
      have he : x*0-y*(-1)=y := by grind
      simpa only [he] using h (-1) 0
    exact ⟨(Int.mul_dvd_mul_iff_left hq).mp hx, (Int.mul_dvd_mul_iff_left hq).mp hy⟩
  · rintro ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ u v
    apply (Int.mul_dvd_mul_iff_left hq).mpr
    refine ⟨a*v-b*u, ?_⟩
    rw [ha,hb]
    grind

theorem coarse_isotropic (q d u v x y : Int) :
    q*q*d ∣ (q*d*x)*(q*d*v)-(q*d*y)*(q*d*u) := by
  refine ⟨d*(x*v-y*u), ?_⟩
  grind

theorem midpoint_parity (m Q : Int) :
    (m+2*Q+1)/2-1=(m+1)/2-1+Q := by omega

end Bgs.WeylCoarseGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.WeylCoarseGuard.annihilator
#print axioms Bgs.WeylCoarseGuard.coarse_isotropic
#print axioms Bgs.WeylCoarseGuard.midpoint_parity
