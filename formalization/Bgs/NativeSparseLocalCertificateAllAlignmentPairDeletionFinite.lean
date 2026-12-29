import Lean
namespace Bgs.NativeSparseLocalCertificateAllAlignmentPairDeletionFinite
/-! Finite certificate core spacing and partner direction arithmetic only. -/
theorem separatedCore (a b r : Nat) (h : a+r≤b) : ∀ i : Nat, i<r → a+i<b := by omega
theorem coreInsideCertificate (c r L i : Nat) (h : c+r≤L) (hi : i<r) : c+i<L := by omega
theorem bothShoreLower (sx sy L : Nat) (hx : L≤sx) (hy : L≤sy) : 2*L≤sx+sy := by omega
end Bgs.NativeSparseLocalCertificateAllAlignmentPairDeletionFinite
#print axioms Bgs.NativeSparseLocalCertificateAllAlignmentPairDeletionFinite.separatedCore
#print axioms Bgs.NativeSparseLocalCertificateAllAlignmentPairDeletionFinite.coreInsideCertificate
