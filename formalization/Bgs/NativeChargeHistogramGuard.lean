import Lean.Elab.Tactic.Omega

namespace Bgs.NativeChargeHistogram

/-- The extra slot loss in the *unitary* estimate is not discarded. -/
theorem nonlinear_reserve (D E pe be nu : Int) (h : D=E+2*be-pe) :
    2*be-D-nu=-(E-pe+nu) := by omega

/-- Optimal retained rank with the cheaper of the two colored order tests.
The 12-color input itself is not asserted here. -/
theorem rank_entropy (D E pe d nu I : Nat)
    (hp : pe≤E) (hD : D+pe≤3*E) (hd : 2*d≤D+24*nu)
    (hI : E≤I) (h : E+nu≤I+pe) : D+d≤15*I := by omega

/-- Atomic one-high-tag loss: in a proper subgroup at least one slot
is left behind; if it uses an entire mixed block, at least one sign is lost. -/
theorem one_high_tag (r d : Nat) (hr : 2≤r) (hd : d+1≤r) :
    d-1≤r-2 := by omega

/-- With two or more high-tag subgroups, each spends a retained slot. -/
theorem several_high_tags (r mass ntags : Nat) (hr : mass≤r)
    (ht : 2≤ntags) : mass-ntags≤r-2 := by omega

/-- Fixed compositions: at most twice the omitted-pair count
can have a nontrivial gap; two factors may be reserved for Hilbert–Schmidt. -/
theorem native_gap_count (m k j lost : Nat) (hm : k+j=m) (hl : lost≤2*j) :
    m-3*j-2≤k-lost-2 := by omega

end Bgs.NativeChargeHistogram

#print axioms Bgs.NativeChargeHistogram.nonlinear_reserve
#print axioms Bgs.NativeChargeHistogram.rank_entropy
#print axioms Bgs.NativeChargeHistogram.one_high_tag
#print axioms Bgs.NativeChargeHistogram.several_high_tags
#print axioms Bgs.NativeChargeHistogram.native_gap_count
