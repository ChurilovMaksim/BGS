import Std
/-! Centered cyclic differences and finite crossing-count bounds, not a
formalization of the CDF Fourier identity, the unitary upper bound, or BGS. -/
namespace Bgs.GaugedPrefixCrossingGuard
def gnum (T j : Int) := T - 1 - 2*j
theorem inner_diff (T j : Int) : gnum T (j+1) - gnum T j = -2 := by
  simp [gnum]; omega
theorem seam_diff (T : Int) : gnum T 0 - gnum T (T-1) = 2*T-2 := by
  simp [gnum]; omega
/-- Twice 1+...+p equals p²+p. -/
private def tri : Nat → Nat
 | 0 => 0
 | n+1 => tri n + (n+1)
theorem crossing_triangle (p : Nat) : 2*tri p = p*p+p := by
  induction p with
  | zero => decide
  | succ p ih =>
    simp only [tri, Nat.mul_add, Nat.mul_succ, Nat.succ_mul]
    omega
/-- The arithmetic upper bound for the unweighted number of teeth in a
two-sided circular interval was cleared of denominators before summing. -/
theorem crossing_count (p A B : Nat) (h : 2*tri p ≤ 2*A+4*B) :
    p*p ≤ 2*A+4*B := by
  rw [crossing_triangle] at h; omega
/-- Native support squared shell contains only its two axis endpoints. -/
theorem isolated_shell (b : Int) (a : Int) (ha : -9 ≤ a) (ha' : a ≤ 9)
    (hb : -1 ≤ b) (hb' : b ≤ 1) (h : 2*a*a-b*b = 162) :
    a = 9 ∧ b = 0 ∨ a = -9 ∧ b = 0 := by
  have haList : a = -9 ∨ a = -8 ∨ a = -7 ∨ a = -6 ∨ a = -5 ∨ a = -4 ∨ a = -3 ∨ a = -2 ∨ a = -1 ∨ a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 ∨ a = 5 ∨ a = 6 ∨ a = 7 ∨ a = 8 ∨ a = 9 := by omega
  have hbList : b = -1 ∨ b = 0 ∨ b = 1 := by omega
  rcases hbList with rfl | rfl | rfl <;>
    rcases haList with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    first | decide | contradiction
end Bgs.GaugedPrefixCrossingGuard
#print axioms Bgs.GaugedPrefixCrossingGuard.inner_diff
#print axioms Bgs.GaugedPrefixCrossingGuard.seam_diff
#print axioms Bgs.GaugedPrefixCrossingGuard.crossing_triangle
#print axioms Bgs.GaugedPrefixCrossingGuard.crossing_count
#print axioms Bgs.GaugedPrefixCrossingGuard.isolated_shell
