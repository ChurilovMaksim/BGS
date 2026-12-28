import Bgs.TraceStatement
import Bgs.Mathlib.TraceMobius
import Mathlib

/-!
# Connecting the literal trace definition to the distinct-index sums

TRACE-001, at orders two and three. The matrix-based partition expression
`TraceStatement.DU` equals the already formalized general `distinctSum`
for a phase list, provided the list represents the actual matrix traces.
The hypothesis is explicit; this module does not assert spectral
representation or unitarity of the native map, or any BGS limit.
-/

open Finset
open scoped BigOperators

namespace Bgs.TracePartitionBridge

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
/-- Finite partition enumeration, checked without a native oracle. -/
theorem partitions_two :
    TraceStatement.partitionsOf 2 =
      { {{0}, {1}}, {{0, 1}} } := by
  decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
/-- All five partitions of three labels, checked by finite enumeration. -/
theorem partitions_three :
    TraceStatement.partitionsOf 3 =
      { {{0}, {1}, {2}}, {{0, 1}, {2}}, {{0, 2}, {1}},
        {{1, 2}, {0}}, {{0, 1, 2}} } := by
  decide +kernel

private noncomputable def blockTerm {k : ℕ} (N : ℕ)
    (m : Fin k → ℤ) (B : Finset (Fin k)) : ℂ :=
  (-1 : ℂ) ^ (B.card - 1) * (Nat.factorial (B.card - 1) : ℂ) *
    TraceStatement.ptr N (∑ a ∈ B, m a)

private theorem block_single {k : ℕ} (N : ℕ) (m : Fin k → ℤ) (i : Fin k) :
    blockTerm N m {i} = TraceStatement.ptr N (m i) := by
  simp [blockTerm]

private theorem block_pair {k : ℕ} (N : ℕ) (m : Fin k → ℤ)
    {i j : Fin k} (h : i ≠ j) :
    blockTerm N m {i,j} = -TraceStatement.ptr N (m i + m j) := by
  have hi : i ∉ ({j} : Finset (Fin k)) := by simpa using h
  rw [blockTerm, Finset.card_pair h, Finset.sum_insert hi, Finset.sum_singleton]
  norm_num

private theorem block_triple {k : ℕ} (N : ℕ) (m : Fin k → ℤ)
    {i j l : Fin k} (hij : i ≠ j) (hil : i ≠ l) (hjl : j ≠ l) :
    blockTerm N m {i,j,l} = 2 * TraceStatement.ptr N (m i + m j + m l) := by
  have hi : i ∉ ({j,l} : Finset (Fin k)) := by simp [hij, hil]
  have hj : j ∉ ({l} : Finset (Fin k)) := by simpa using hjl
  rw [blockTerm, Finset.card_insert_of_notMem hi, Finset.card_pair hjl,
    Finset.sum_insert hi, Finset.sum_insert hj, Finset.sum_singleton]
  norm_num
  rw [add_assoc]

/-- Exact order-two expansion of the actual partition expression. -/
theorem DU_two_expand (N : ℕ) (m : Fin 2 → ℤ) :
    TraceStatement.DU N 2 m =
      TraceStatement.ptr N (m 0) * TraceStatement.ptr N (m 1) -
        TraceStatement.ptr N (m 0 + m 1) := by
  change (∑ π ∈ TraceStatement.partitionsOf 2, ∏ B ∈ π, blockTerm N m B) = _
  rw [partitions_two, Finset.sum_insert (by decide), Finset.sum_singleton]
  rw [Finset.prod_insert (by decide)]
  simp only [Finset.prod_singleton, block_single, block_pair N m (by decide : (0 : Fin 2) ≠ 1)]
  ring

/-- Exact order-three expansion of the actual partition expression. -/
theorem DU_three_expand (N : ℕ) (m : Fin 3 → ℤ) :
    TraceStatement.DU N 3 m =
      TraceStatement.ptr N (m 0) * TraceStatement.ptr N (m 1) * TraceStatement.ptr N (m 2)
        - TraceStatement.ptr N (m 0 + m 1) * TraceStatement.ptr N (m 2)
        - TraceStatement.ptr N (m 0 + m 2) * TraceStatement.ptr N (m 1)
        - TraceStatement.ptr N (m 1 + m 2) * TraceStatement.ptr N (m 0)
        + 2 * TraceStatement.ptr N (m 0 + m 1 + m 2) := by
  change (∑ π ∈ TraceStatement.partitionsOf 3, ∏ B ∈ π, blockTerm N m B) = _
  rw [partitions_three]
  repeat' rw [Finset.sum_insert (by decide)]
  simp only [Finset.sum_singleton]
  repeat' rw [Finset.prod_insert (by decide)]
  simp only [Finset.prod_singleton, block_single,
    block_pair N m (by decide : (0 : Fin 3) ≠ 1),
    block_pair N m (by decide : (0 : Fin 3) ≠ 2),
    block_pair N m (by decide : (1 : Fin 3) ≠ 2),
    block_triple N m (by decide : (0 : Fin 3) ≠ 1)
      (by decide : (0 : Fin 3) ≠ 2) (by decide : (1 : Fin 3) ≠ 2)]
  ring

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

/-- Order-three expansion of the arbitrary-order distinctSum. -/
theorem distinct_three_expand {N : ℕ} (x : Fin N → ℝ) (m : Fin 3 → ℤ) :
    Bgs.Mathlib.distinctSum x m =
      Bgs.Mathlib.traceZ x (m 0) * Bgs.Mathlib.traceZ x (m 1) * Bgs.Mathlib.traceZ x (m 2)
        - Bgs.Mathlib.traceZ x (m 0 + m 1) * Bgs.Mathlib.traceZ x (m 2)
        - Bgs.Mathlib.traceZ x (m 0 + m 2) * Bgs.Mathlib.traceZ x (m 1)
        - Bgs.Mathlib.traceZ x (m 1 + m 2) * Bgs.Mathlib.traceZ x (m 0)
        + 2 * Bgs.Mathlib.traceZ x (m 0 + m 1 + m 2) := by
  have h := Bgs.Mathlib.distinct_sum_cons (k := 2) x (m 0) (Fin.tail m)
  rw [Fin.cons_self_tail] at h
  rw [h]
  simp [distinct_two_expand, Fin.sum_univ_two, Fin.tail,
    Function.update_of_ne, (by decide : (0 : Fin 2) ≠ 1),
    (by decide : (1 : Fin 2) ≠ 0), add_comm, add_left_comm, add_assoc]
  <;> ring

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

#print axioms partitions_two
#print axioms partitions_three
#print axioms DU_two_expand
#print axioms DU_three_expand
#print axioms distinct_two_expand
#print axioms distinct_three_expand
#print axioms DU_two_eq_distinctSum
#print axioms DU_three_eq_distinctSum

end Bgs.TracePartitionBridge
