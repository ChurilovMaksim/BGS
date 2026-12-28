import Std

/-! Exact adjugate arithmetic behind the rational-order bound.
No analytic native Hellinger or raw spectral asymptotic formalization. -/
namespace Bgs.RankfreeSparseNetworkFinite

theorem adjugate_orders (a b c d x y m u v : Int)
    (h1 : a*x+b*y=m*u) (h2 : c*x+d*y=m*v) :
    (a*d-b*c)*x=m*(d*u-b*v) ∧ (a*d-b*c)*y=m*(a*v-c*u) := by
  constructor
  · calc
      (a*d-b*c)*x = d*(a*x+b*y)-b*(c*x+d*y) := by
        simp only [Int.sub_mul, Int.mul_add]
        simp only [Int.mul_left_comm, Int.mul_comm]
        omega
      _ = m*(d*u-b*v) := by
        rw [h1,h2,Int.mul_sub]
        simp only [Int.mul_left_comm]
  · calc
      (a*d-b*c)*y = a*(c*x+d*y)-c*(a*x+b*y) := by
        simp only [Int.sub_mul, Int.mul_add]
        simp only [Int.mul_left_comm, Int.mul_comm]
        omega
      _ = m*(a*v-c*u) := by
        rw [h1,h2,Int.mul_sub]
        simp only [Int.mul_left_comm]

theorem normalized_power_count (s q p u : Nat) (hs : s = 2*p+u)
    (hq : q ≤ u/2) (hn : 0 < p+q) :
    p+q+1 ≤ s := by omega

theorem exponential_pair_margin (H k h : Int) (hm : h*k < H) :
    0 < H-h*k := by omega

#print axioms adjugate_orders
#print axioms normalized_power_count
#print axioms exponential_pair_margin
end Bgs.RankfreeSparseNetworkFinite
