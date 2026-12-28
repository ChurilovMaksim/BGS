import Std

/-! Narrow finite arithmetic guards for the auxiliary Schur transfer proof.
No formalization of Schur orthogonality, Casimir, Haar or native mixing. -/
namespace HarmonicSchurGenusFinite

theorem support_count (d original auxiliary : Nat)
    (ho : original ≤ d) (ha : auxiliary ≤ d) : original + auxiliary ≤ 2*d := by omega

theorem two_matching_cost (d a b : Nat)
    (ha : a ≤ 2*d) (hb : b ≤ 2*d) : a+b ≤ 4*d := by omega

theorem length_recovery (d old new : Nat) (h : old ≤ new + 4*d) : old - 4*d ≤ new := by omega

theorem exponent_cost (n d : Nat) :
    n^(43*d) * n^(4*d) * n^(2*d) = n^(49*d) := by
  rw [← Nat.pow_add, ← Nat.pow_add]
  congr 1
  omega

theorem catalog_cost (n d : Nat) : n^(32*d)*n^(8*d)*n^(3*d) = n^(43*d) := by
  rw [← Nat.pow_add, ← Nat.pow_add]
  congr 1
  omega

theorem example_raw_corridor :
    (25 : Nat) < 30 ∧ 97*5 < 3*175 ∧ 57*2 < 175 ∧
       82*2 < 175 ∧ 27*8 < 5*50 := by decide

end HarmonicSchurGenusFinite

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms HarmonicSchurGenusFinite.support_count
#print axioms HarmonicSchurGenusFinite.two_matching_cost
#print axioms HarmonicSchurGenusFinite.length_recovery
#print axioms HarmonicSchurGenusFinite.exponent_cost
#print axioms HarmonicSchurGenusFinite.catalog_cost
#print axioms HarmonicSchurGenusFinite.example_raw_corridor
