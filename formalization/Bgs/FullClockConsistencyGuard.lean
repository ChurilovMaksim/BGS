import Std
namespace Bgs.FullClockConsistencyGuard
theorem full_centered_grid_weight (N m : Int) (h : 5*N ≤ 4*m) :
    5*(-22*m + 16*(N-1)) ≤ -46*m-80 := by omega
theorem clock_fejer_band_weight (m Q : Int) (h : 2*m < Q) :
    Q < 2*(Q-m) := by omega
-- Arithmetic only: the physical Gram and spectral sieve are unformalized.
end Bgs.FullClockConsistencyGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.FullClockConsistencyGuard.full_centered_grid_weight
#print axioms Bgs.FullClockConsistencyGuard.clock_fejer_band_weight
