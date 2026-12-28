import Std
namespace Bgs.DirichletOperatorGuard
theorem common_period_bulk (N m : Int) (lo : 5*N ≤ 4*m) (hi : 4*m ≤ 7*N) :
  5*(4*N) ≤ 16*m ∧ 16*m ≤ 7*(4*N) := by omega
theorem short_lag_gap (k m : Int) (hk : k=4*m) (hm : 0 ≤ m) :
  2*m ≤ k := by omega
-- Integer clock margins only, not the physical fibre operator proof.
end Bgs.DirichletOperatorGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.DirichletOperatorGuard.common_period_bulk
#print axioms Bgs.DirichletOperatorGuard.short_lag_gap
