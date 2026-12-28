import Std

/-! Narrow finite arithmetic guards for deterministic repeated-index completion,
positive factorial leading normalization and multivariate degree cap.
Not formalization of the harmonic/Schur or probability theorem. -/
namespace HarmonicSchurRepeatedFinite

theorem discrepancy_preserved (a b k : Nat) (_ha : k ≤ a) (hb : k ≤ b) :
    (a-k)-(b-k)=a-b := by omega

theorem defect_lower (r equalPairs defect : Nat) (h : r = equalPairs + defect)
    (d inserted : Nat) (hd : r = d + inserted) (hm : inserted ≤ equalPairs) : defect ≤ d := by omega

theorem completion_support (d original auxiliary : Nat)
    (ho : original ≤ d) (ha : auxiliary ≤ d) : original+auxiliary≤2*d := by omega

theorem tilt_degree_cap (r total margin : Nat) (h : total+margin ≤ r) (hm : 2 ≤ margin) :
    total+2≤r := by omega

theorem pair_cost (n d : Nat) : n^(4*d)*n^(4*d)=n^(8*d) := by
  rw [← Nat.pow_add]
  congr 1
  omega

theorem mixed_exponent_cost (n d : Nat) : n^(43*d)*n^(4*d)*n^(2*d)=n^(49*d) := by
  rw [← Nat.pow_add, ← Nat.pow_add]
  congr 1
  omega

end HarmonicSchurRepeatedFinite

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms HarmonicSchurRepeatedFinite.discrepancy_preserved
#print axioms HarmonicSchurRepeatedFinite.defect_lower
#print axioms HarmonicSchurRepeatedFinite.completion_support
#print axioms HarmonicSchurRepeatedFinite.tilt_degree_cap
#print axioms HarmonicSchurRepeatedFinite.pair_cost
#print axioms HarmonicSchurRepeatedFinite.mixed_exponent_cost
