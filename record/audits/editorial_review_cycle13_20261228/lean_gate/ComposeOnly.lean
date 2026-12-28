import DUNarrowOnly
import DistinctPublicOnly

namespace Bgs.TracePartitionBridge

/-- Matrix partition expression equals the full distinct-index sum at order
two, conditional only on the supplied trace representation. -/
theorem DU_two_eq_distinctSum {N : ℕ} (x : Fin N → ℝ) (m : Fin 2 → ℤ)
    (htrace : ∀ s : ℤ, TraceStatement.ptr N s = Bgs.Mathlib.traceZ x s) :
    TraceStatement.DU N 2 m = Bgs.Mathlib.distinctSum x m := by
  rw [DU_two_expand, distinct_two_expand]
  simp only [htrace]

/-- Matrix partition expression equals the full distinct-index sum at order
three, conditional only on the supplied trace representation. -/
theorem DU_three_eq_distinctSum {N : ℕ} (x : Fin N → ℝ) (m : Fin 3 → ℤ)
    (htrace : ∀ s : ℤ, TraceStatement.ptr N s = Bgs.Mathlib.traceZ x s) :
    TraceStatement.DU N 3 m = Bgs.Mathlib.distinctSum x m := by
  rw [DU_three_expand, distinct_three_expand]
  simp only [htrace]


#print axioms DU_two_eq_distinctSum
#print axioms DU_three_eq_distinctSum
end Bgs.TracePartitionBridge
