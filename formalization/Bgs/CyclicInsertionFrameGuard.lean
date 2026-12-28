import Std
namespace Bgs.CyclicInsertionFrameGuard

theorem central_compression_rate
    (J cap k : Int) (hcap : cap ≤ 2*J) (hclock : 6*J ≤ k) :
    -22*(k-2*cap)+16*(2*J+1) ≤ -12*J+16 := by omega

theorem complete_plateau_deck_rate
    (N m : Int) (hclock : 5*N ≤ 4*m) :
    5*(-22*m+16*(N-1)) ≤ -46*m-80 := by omega

theorem local_barrier_weight
    (base part : Int) (hbase : 0 ≤ base) (hpart : 0 ≤ part) :
    3*(2*base+2*part)+10*base ≤ 10*(2*base+part) := by omega

end Bgs.CyclicInsertionFrameGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.CyclicInsertionFrameGuard.central_compression_rate
#print axioms Bgs.CyclicInsertionFrameGuard.complete_plateau_deck_rate
#print axioms Bgs.CyclicInsertionFrameGuard.local_barrier_weight
