import Std
/-! Exact rational-grid arithmetic of the arbitrary calendar tube mask.
The convex arrangement/Fourier estimates and native operator theory are
mathematical arguments, not encoded here. -/
namespace Bgs.ArbitraryCalendarTube

theorem no_nonzero_multiple (D z k : Int) (hD : 0 < D)
    (hlo : -D < z) (hhi : z < D) (hz : z = D*k) : k = 0 := by
  by_cases hn : k = 0
  · exact hn
  · exfalso
    have hk : 1 ≤ k ∨ k ≤ -1 := by omega
    rcases hk with h | h
    · have H := Int.mul_le_mul_of_nonneg_left h (show 0 ≤ D by omega)
      rw [Int.mul_one, ← hz] at H
      omega
    · have H := Int.mul_le_mul_of_nonneg_left h (show 0 ≤ D by omega)
      rw [Int.mul_neg, Int.mul_one, ← hz] at H
      omega

theorem row1_unique_lift (D x y xp k : Int) (hD : 0 < D)
    (hx : -2*D ≤ 10000*x ∧ 10000*x ≤ 2*D)
    (hy : -2*D ≤ 10000*y ∧ 10000*y ≤ 2*D)
    (hp : -2*D ≤ 10000*xp ∧ 10000*xp ≤ 2*D)
    (h : xp-3*x+4*y = D*k) : k = 0 := by
  exact no_nonzero_multiple D (xp-3*x+4*y) k hD (by omega) (by omega) h

theorem row2_unique_lift (D x y yp k : Int) (hD : 0 < D)
    (hx : -2*D ≤ 10000*x ∧ 10000*x ≤ 2*D)
    (hy : -2*D ≤ 10000*y ∧ 10000*y ≤ 2*D)
    (hp : -2*D ≤ 10000*yp ∧ 10000*yp ≤ 2*D)
    (h : yp+2*x-3*y = D*k) : k = 0 := by
  exact no_nonzero_multiple D (yp+2*x-3*y) k hD (by omega) (by omega) h

theorem narrow_alias_unique (N v w k : Int) (hN : 0 < N)
    (hv : -N ≤ 100*v ∧ 100*v ≤ N)
    (hw : -N ≤ 100*w ∧ 100*w ≤ N)
    (h : v-w=N*k) : v=w := by
  have hk := no_nonzero_multiple N (v-w) k hN (by omega) (by omega) h
  rw [hk, Int.mul_zero] at h
  omega

end Bgs.ArbitraryCalendarTube
#print axioms Bgs.ArbitraryCalendarTube.no_nonzero_multiple
#print axioms Bgs.ArbitraryCalendarTube.row1_unique_lift
#print axioms Bgs.ArbitraryCalendarTube.row2_unique_lift
#print axioms Bgs.ArbitraryCalendarTube.narrow_alias_unique

