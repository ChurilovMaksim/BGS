import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

namespace Bgs.NativeMultiHole
open scoped BigOperators

theorem shell_telescoping (x : ℝ) (k : ℕ) :
    1 = x^k + (1-x) * ∑ i ∈ Finset.range k, x^i := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, pow_succ]
    linarith [ih, show x^k*x+(1-x)*x^k=x^k by ring]

theorem signed_half_power_bookkeeping (n m c v : ℤ)
    (h : n=2*m-7*v-2*c) :
    -4*v-n+2*(m-2*v-c) = -v := by omega

theorem growing_cutoff_algebra (logN logm H : ℝ) (h : 0 ≤ logN)
    (r : H*logm ≤ logN/32) :
    (5/2)*H*logm - logN/2 ≤ -13*logN/32 ∧
      4*H*logm-logN ≤ -7*logN/8 := by
  constructor <;> linarith

#print axioms shell_telescoping
#print axioms signed_half_power_bookkeeping
#print axioms growing_cutoff_algebra
end Bgs.NativeMultiHole
