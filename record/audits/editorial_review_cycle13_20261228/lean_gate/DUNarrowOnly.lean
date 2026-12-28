import Bgs.TraceStatement
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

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


#print axioms partitions_two
#print axioms partitions_three
#print axioms block_single
#print axioms block_pair
#print axioms block_triple
#print axioms DU_two_expand
#print axioms DU_three_expand
end Bgs.TracePartitionBridge
