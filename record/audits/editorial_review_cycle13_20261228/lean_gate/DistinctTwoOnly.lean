import Bgs.Mathlib.TraceMobius
import Mathlib

open Finset
open scoped BigOperators
namespace Bgs.TracePartitionBridge

/-- Base of the existing arbitrary-order recursion. -/
private theorem distinct_zero {N : ℕ} (x : Fin N → ℝ) (m : Fin 0 → ℤ) :
    Bgs.Mathlib.distinctSum x m = 1 := by
  classical
  have hinj : ∀ j : Fin 0 → Fin N, Function.Injective j := by
    intro j a
    exact Fin.elim0 a
  simp [Bgs.Mathlib.distinctSum, hinj]

private theorem distinct_one {N : ℕ} (x : Fin N → ℝ) (m : Fin 1 → ℤ) :
    Bgs.Mathlib.distinctSum x m = Bgs.Mathlib.traceZ x (m 0) := by
  have h := Bgs.Mathlib.distinct_sum_cons (k := 0) x (m 0) (Fin.tail m)
  rw [Fin.cons_self_tail] at h
  simpa [distinct_zero] using h

/-- Order-two expansion of the *same* arbitrary-order distinctSum used in
TraceMobiusGeneral, derived by its existing recursion. -/
theorem distinct_two_expand {N : ℕ} (x : Fin N → ℝ) (m : Fin 2 → ℤ) :
    Bgs.Mathlib.distinctSum x m =
      Bgs.Mathlib.traceZ x (m 0) * Bgs.Mathlib.traceZ x (m 1) -
        Bgs.Mathlib.traceZ x (m 0 + m 1) := by
  have h := Bgs.Mathlib.distinct_sum_cons (k := 1) x (m 0) (Fin.tail m)
  rw [Fin.cons_self_tail] at h
  have h' : Bgs.Mathlib.distinctSum x m =
      Bgs.Mathlib.traceZ x (m 0) * Bgs.Mathlib.traceZ x (m 1) -
        Bgs.Mathlib.traceZ x (m 1 + m 0) := by
    simpa [distinct_one, Fin.sum_univ_one, Fin.tail] using h
  rw [add_comm (m 1) (m 0)] at h'
  exact h'


#print axioms distinct_zero
#print axioms distinct_one
#print axioms distinct_two_expand
end Bgs.TracePartitionBridge
