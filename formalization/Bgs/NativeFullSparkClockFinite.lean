import Std
/-! Finite swap, support and difference-set rank bounds. The analytic
sampling determinant and Lindemann--Weierstrass are not represented here. -/
namespace Bgs.NativeFullSparkClockFinite

theorem strict_rearrangement_swap (a b m n : Int) (ha : b<a) (hm : n<m) :
  b*m+a*n<a*m+b*n := by
  have h : 0<(a-b)*(m-n) := Int.mul_pos (by omega) (by omega)
  simp [Int.sub_mul, Int.mul_sub] at h
  omega

theorem spectral_support_bound (N r q D : Nat) (hr : 1≤r) (hq : q+r≤N+1) (hD : D≤q) :
  r+D-1≤N := by omega

theorem zero_count_bound (q z : Nat) (h : 1≤q) (hz : z<q) : z≤q-1 := by omega

theorem irregular_calendar (P r N D : Nat) (h : D=P*(P-1)+1) (h' : r+D-1≤N) :
  P*(P-1)+r≤N := by omega
end Bgs.NativeFullSparkClockFinite
#print axioms Bgs.NativeFullSparkClockFinite.strict_rearrangement_swap
#print axioms Bgs.NativeFullSparkClockFinite.spectral_support_bound
#print axioms Bgs.NativeFullSparkClockFinite.zero_count_bound
#print axioms Bgs.NativeFullSparkClockFinite.irregular_calendar
