import Std
namespace Bgs.NativeCyclicLocalRepeatGuard

-- Twice the exponents keep the arithmetic integral.
def twiceManyClumpExponent (p j : Int) : Int := 3*p-2-j

theorem rank_three_clumps
    (p q j : Int) (_hp : 2 ≤ p) (hq : p ≤ q)
    (hj : q+2*p ≤ j) :
    twiceManyClumpExponent p j ≤ -2 := by
  unfold twiceManyClumpExponent
  omega

theorem rank_four_clumps
    (p q j : Int) (_hp : 2 ≤ p) (hq : p ≤ q)
    (hj : q+3*p ≤ j) :
    twiceManyClumpExponent p j ≤ -p-2 := by
  unfold twiceManyClumpExponent
  omega

theorem rank_five_clumps
    (p q j : Int) (_hp : 2 ≤ p) (hq : p ≤ q)
    (hj : q+4*p ≤ j) :
    twiceManyClumpExponent p j ≤ -2*p-2 := by
  unfold twiceManyClumpExponent
  omega

theorem one_clump_extra_anchors (k q j : Int)
    (hk : 3 ≤ k) (hq : 2 ≤ q) (hj : k+q-1 ≤ j) :
    2-j ≤ -2 := by omega

theorem single_mark_band_balance (k j : Int) (h : k ≤ j) :
    3-j ≤ 3-k ∧ 4-j ≤ 4-k := by omega

theorem cyclic_cut_rank (q len rank : Int)
    (h : 2*len ≤ q) (h2 : q-len ≤ rank) :
    q ≤ 2*rank := by omega

end Bgs.NativeCyclicLocalRepeatGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeCyclicLocalRepeatGuard.rank_three_clumps
#print axioms Bgs.NativeCyclicLocalRepeatGuard.rank_four_clumps
#print axioms Bgs.NativeCyclicLocalRepeatGuard.rank_five_clumps
#print axioms Bgs.NativeCyclicLocalRepeatGuard.one_clump_extra_anchors
#print axioms Bgs.NativeCyclicLocalRepeatGuard.single_mark_band_balance
#print axioms Bgs.NativeCyclicLocalRepeatGuard.cyclic_cut_rank
