import Std
namespace Bgs.RankTwoObservableFinite

-- Elementary oriented determinant factor of the written 3x3 matrix proof.
theorem oriented_factor (a b c u v : Int) :
  a*b*c*u + (-c)*(-b)*(-a)*v = a*b*c*(u-v) := by grind

theorem nonzero_three_distinct (h1 h2 h3 u v : Int)
  (h12 : h1 ≠ h2) (h23 : h2 ≠ h3) (h31 : h3 ≠ h1) (huv : u ≠ v) :
  (h1-h2)*(h2-h3)*(h3-h1)*(u-v) ≠ 0 := by
  exact Int.mul_ne_zero (Int.mul_ne_zero (Int.mul_ne_zero (by omega) (by omega)) (by omega)) (by omega)

theorem singleton_from_two_rank (s t : Nat) (hs : 0 < s) (ht : 0 < t)
    (hr : 2*min s t ≤ 2) : s=1 ∨ t=1 := by
  rcases Nat.le_total s t with h | h
  · rw [Nat.min_eq_left h] at hr; left; omega
  · rw [Nat.min_eq_right h] at hr; right; omega

end Bgs.RankTwoObservableFinite
