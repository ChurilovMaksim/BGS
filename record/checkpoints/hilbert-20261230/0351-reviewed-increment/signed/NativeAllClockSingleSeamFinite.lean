import Lean

/-! Exact finite proof kernels: one displaced seam vs divisibility,
partial-bijection overlap and forced-equality arithmetic; no asymptotic formalization. -/
namespace Bgs.NativeAllClockSingleSeamFinite

theorem displaced (m k h r : Nat) (hm : k*h+r=m) (hr : 0<r) : k*h<m := by omega
theorem noLostOffsets (k h m : Nat) (hm : k*h=m) : h*k=m := by rw [Nat.mul_comm]; exact hm
theorem singletonRefund (k h m r : Nat) (hm : k*h+r=m) : k*h=m-r := by omega
theorem nonLoopBudget (m r H E L : Nat) (he : m ≤ E+2*r)
    (hl : L+H ≤ m-r) (hr : r≤m) : H ≤ (E-L)+r := by omega
theorem forcedRank (nonloops rank H r : Nat) (hf : nonloops≤2*rank)
    (hg : H≤nonloops+r) : H ≤ 2*rank+r := by omega
theorem distinctOrdinarySeam (r : Nat) (hr : 0<r) : 1<r+1 := by omega

end Bgs.NativeAllClockSingleSeamFinite
#print axioms Bgs.NativeAllClockSingleSeamFinite.nonLoopBudget
#print axioms Bgs.NativeAllClockSingleSeamFinite.forcedRank
