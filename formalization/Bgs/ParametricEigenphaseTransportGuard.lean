
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.ParametricTransport

theorem two_point_peierls (a x y : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) :
    (a*x + (1-a)*y)^2 ≤ a*x^2 + (1-a)*y^2 := by
  have hc : 0 ≤ a*(1-a)*(x-y)^2 :=
    mul_nonneg (mul_nonneg ha (sub_nonneg.mpr hb)) (sq_nonneg _)
  have he : a*x^2 + (1-a)*y^2 - (a*x + (1-a)*y)^2 =
      a*(1-a)*(x-y)^2 := by ring
  linarith

theorem charge_large_mover (a b c : ℝ) (hab : b ≤ a) (hc : c ≤ 1) :
    a + c + b ≤ 2*a + 1 := by linarith

theorem bad_square_as_ordered_pairs (n : ℕ) :
    n^2 = n*(n-1)+n := by
  cases n with
  | zero => rfl
  | succ k =>
    rw [Nat.succ_sub_one]
    ring

#print axioms two_point_peierls
#print axioms charge_large_mover
#print axioms bad_square_as_ordered_pairs

end Bgs.ParametricTransport
