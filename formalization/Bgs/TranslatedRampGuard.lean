import Std
namespace Bgs.TranslatedRampGuard
theorem long_segment_margin (k j h D : Int)
    (hj : 2*j ≤ k) (hh : 88*h ≤ k) (hD : 100*D ≤ k+100) (hk : 0 ≤ k) :
    -22*(k-j-2*h)+16*(11*D+1) ≤ -8*k+192 := by omega
theorem strict_negative_complement (q p : Int) (h : q < 3*p) :
    0 < 24*p-8*q := by omega
-- Integer margins only, not the physical aliases or limiting signed sum.
end Bgs.TranslatedRampGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.TranslatedRampGuard.long_segment_margin
#print axioms Bgs.TranslatedRampGuard.strict_negative_complement
