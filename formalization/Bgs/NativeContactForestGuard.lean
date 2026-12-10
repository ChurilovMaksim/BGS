import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.NativeContactForest

/-- The saturating graph-edge contour remains positive even for one fixed
endpoint or a loop. The only analytic input is monotonicity of the two slopes. -/
theorem signed_edge_damping (v w pv pw : ℝ)
    (h : 0 ≤ (v-w)*(pv-pw)) :
    2*(v*pv+w*pw) ≤ 3*(v*pv+w*pw)-(v*pw+w*pv) := by
  nlinarith [h]

/-- Accounting for all external endpoint blocks gives exactly the
un-normalized Frobenius exponent, independent of whether the two endpoints meet. -/
theorem identified_frobenius_exponent (r j k e : ℤ)
    (hk : k=r+1-j) :
    (k-e-r)+e = 1-j := by omega

/-- The collision rank bounds the support, not the number of active edges. -/
theorem nonisolated_le_twice_rank {ι : Type*} (s : Finset ι) (b : ι → ℕ)
    (hb : ∀ i ∈ s, 2 ≤ b i) :
    (∑ i ∈ s, b i) ≤ 2*(∑ i ∈ s, (b i-1)) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have h := hb i hi
  omega

/-- The local perturbation of a convex contour is paid by incidence-weighted
diagonal terms, also when a repeated position appears on both ends. -/
theorem edge_mixed_absolute (u v fu fv : ℝ)
    (h : 0 ≤ (u-v)*(fu-fv)) :
    (u+v)*(fu+fv) ≤ 2*(u*fu+v*fv) := by nlinarith [h]

/-- The log-tail coefficient driving exp(-c r) after cutting at Kr/log N. -/
theorem positive_rate_margin {C k gamma delta target : ℝ}
    (h : C+target < k*(1/2-gamma-delta)) :
    C+k*(gamma+delta-1/2) < -target := by linarith

end Bgs.NativeContactForest
#print axioms Bgs.NativeContactForest.signed_edge_damping
#print axioms Bgs.NativeContactForest.identified_frobenius_exponent
#print axioms Bgs.NativeContactForest.nonisolated_le_twice_rank
#print axioms Bgs.NativeContactForest.edge_mixed_absolute
#print axioms Bgs.NativeContactForest.positive_rate_margin
