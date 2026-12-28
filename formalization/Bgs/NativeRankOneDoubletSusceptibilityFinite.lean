import Std

/-! Finite kernel for BGS-TRACE-2008. This file proves the positive-bonus
bound for all natural-cost lists and checks selected weighted cycles by
exhaustion. It does not formalize inverse interlacing or a point-process
limit. There are no external axioms or compilation-only decision macros. -/

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

namespace Bgs.NativeRankOneDoubletSusceptibilityFinite

/-- Positive part of the unspent threshold, summed over chosen edges. -/
def rebate (q : Nat) : List Nat → Nat
  | [] => 0
  | h :: hs => (q - h) + rebate q hs

theorem edgeDual (q h : Nat) : q ≤ h + (q - h) := by
  omega

/-- Integer-scaled bonus relaxation, without any adjacency assumption. -/
theorem listDual (q : Nat) (hs : List Nat) :
    q * hs.length ≤ hs.sum + rebate q hs := by
  induction hs with
  | nil => simp [rebate]
  | cons h hs ih =>
    have he := edgeDual q h
    simp only [List.length_cons, Nat.mul_succ, List.sum_cons, rebate]
    omega

/-- A feasible chosen list can be charged to a larger full rebate. -/
theorem affordableDual (q budget fullBonus : Nat) (hs : List Nat)
    (hc : hs.sum ≤ budget) (hb : rebate q hs ≤ fullBonus) :
    q * hs.length ≤ budget + fullBonus :=
  Nat.le_trans (listDual q hs) (Nat.add_le_add hc hb)

def cyclic (n mask : Nat) : Bool :=
  (List.range n).all fun i =>
    !(mask.testBit i && mask.testBit ((i + 1) % n))

def indices (n mask : Nat) : List Nat :=
  (List.range n).filter fun i => mask.testBit i

def weight (hs : List Nat) (mask : Nat) : Nat :=
  ((indices hs.length mask).map fun i => hs[i]!).sum

/-- Exhaustive finite specification, not an asymptotic solver. -/
def capacity (hs : List Nat) (budget : Nat) : Nat :=
  ((List.range (2 ^ hs.length)).map fun mask =>
    if cyclic hs.length mask && decide (weight hs mask ≤ budget) then
      (indices hs.length mask).length
    else 0).foldl max 0

/-- The first and last cycle edges conflict, unlike on an open path. -/
theorem wrapControl : cyclic 6 33 = false := by decide

/-- An isolated ultra-cheap middle edge can be the wrong greedy choice. -/
theorem nonGreedyControl : capacity [2, 1, 2, 100, 100, 100] 4 = 2 := by decide

theorem oddClockControl : capacity [1, 1, 1, 1, 1] 3 = 2 := by decide
theorem evenClockControl : capacity [1, 1, 1, 1, 1, 1] 3 = 3 := by decide
theorem zeroBudgetControl : capacity [1, 2, 1, 2, 1] 0 = 0 := by decide

end Bgs.NativeRankOneDoubletSusceptibilityFinite
