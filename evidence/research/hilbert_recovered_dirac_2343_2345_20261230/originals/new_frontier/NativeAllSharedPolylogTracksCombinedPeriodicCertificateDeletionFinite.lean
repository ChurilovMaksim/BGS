import Lean
namespace Bgs.NativeAllSharedPolylogTracksCombinedPeriodicCertificateDeletionFinite
/-! Finite periodic predecessor and combined core budget arithmetic only. -/
theorem predecessorInsideEarlier (a b L R p : Nat)
    (hab : a<b) (hg : b+2*R≤a+L) (hp : p<R) :
    a≤b-1 ∧ b+p-1<a+L := by omega

theorem combinedCoreBudget (S Js Jp R Rp : Nat)
    (hs : R*Js≤S) (hp : Rp*Jp≤S) : R*Js+Rp*Jp≤2*S := by omega

theorem overlapLength (a b L R : Nat) (_hab : a≤b) (h : b+2*R≤a+L) :
    2*R≤a+L-b := by omega
end Bgs.NativeAllSharedPolylogTracksCombinedPeriodicCertificateDeletionFinite
#print axioms Bgs.NativeAllSharedPolylogTracksCombinedPeriodicCertificateDeletionFinite.predecessorInsideEarlier
#print axioms Bgs.NativeAllSharedPolylogTracksCombinedPeriodicCertificateDeletionFinite.combinedCoreBudget
