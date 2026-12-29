import Lean

/-! Exact finite arithmetic of the disjoint two-anchor calendar and
its Abel coefficient. The uniform physical monitor estimate and
symmetric-function character argument are analytic, not formalized here. -/
namespace NativeBalancedMultiAnchorScalarSewingFejer
theorem difference_index (L d s : Nat) (hd : d≤L) :
    s+d<L ↔ s<L-d := by omega

theorem anchor_length (m r : Nat) (h : 2*r≤m) :
    m-r-r+1=m-2*r+1 := by omega

theorem exact_abel_coefficient (m r d : Nat) (hm : 2*r≤m) :
    m-2*r+1-d = m+1-(2*r+d) := by omega

theorem diagonal_fejer_lower (N L off : Nat) :
    N*L*L ≤ N*L*L+off := by omega

end NativeBalancedMultiAnchorScalarSewingFejer
