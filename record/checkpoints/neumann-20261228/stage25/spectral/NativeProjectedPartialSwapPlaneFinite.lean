import Std
namespace Bgs.NativeProjectedPartialSwapPlaneFinite
-- Kernel-checkable finite arithmetic guards, not the continuum/transfer theorem.

def a : Nat := 41
def b : Nat := 1681
def N : Nat := a*b

theorem unequal_cross_rank_fixture : 41*a*a ≤ N := by decide

theorem equal_parity_nondegenerate_fixture : 99*(41^2+1) < 100*(41^2-1) := by decide

theorem dimension_floor_fixture : 10*6 ≤ 60 := by decide

theorem even_cross_gain_fixture : 6*100 ≤ 625 := by decide

theorem gap_floor_fixture : ∀ (g C : Nat), 2*C ≤ g → C ≤ g-C := by omega

theorem unequal_ratio_margin_fixture : 100*(1000+3*41) < 7*1000*41 := by decide
end Bgs.NativeProjectedPartialSwapPlaneFinite
