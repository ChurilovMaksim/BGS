import Std

/-! BGS-TRACE-2013. The finite kernel fills a prescribed amount against a
list of capacities, proves the aggregate two-budget identity, and exhausts
a specific six-gap cycle. No analytic or asymptotic statement is formalized. -/

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

namespace Bgs.FixedPhaseDoubletSusceptibilityFinite

/-- After exact and zero displacements, the remaining budget fits. -/
theorem residualTwoBudget (left right total target : Nat)
    (hl : left ≤ target) (hr : target + right ≤ total) :
    target - left ≤ total - left - right ∧
    left + (target - left) = target := by omega

inductive Fits : List Nat → List Nat → Prop where
  | nil : Fits [] []
  | cons {x c : Nat} {xs cs : List Nat} : x ≤ c → Fits xs cs → Fits (x::xs) (c::cs)

/-- Integer-scaled free gaps realize every intermediate integer total. -/
theorem fillCapacities (caps : List Nat) (q : Nat) (hq : q ≤ caps.sum) :
    ∃ spend : List Nat, spend.sum = q ∧ Fits spend caps := by
  induction caps generalizing q with
  | nil =>
    simp at hq
    subst q
    exact ⟨[], rfl, .nil⟩
  | cons c cs ih =>
    simp only [List.sum_cons] at hq
    have hr : q - min q c ≤ cs.sum := by omega
    obtain ⟨xs, hs, hb⟩ := ih (q - min q c) hr
    refine ⟨min q c :: xs, ?_, .cons (Nat.min_le_right q c) hb⟩
    simp only [List.sum_cons, hs]
    omega

def starts (n m : Nat) := (List.range n).filter fun i => m.testBit i
def next (n i : Nat) := (i + 1) % n

def valid (n m : Nat) : Bool :=
  (List.range n).all fun i => !(m.testBit i && m.testBit (next n i))

def leftCost (w : List Nat) (m : Nat) : Nat :=
  ((starts w.length m).map fun i => w[i]!).sum

def rightCost (w : List Nat) (m : Nat) : Nat :=
  ((starts w.length m).map fun i => w[next w.length i]!).sum

def fixedCapacity (w : List Nat) (target : Nat) : Nat :=
  ((List.range (2 ^ w.length)).map fun m =>
    if valid w.length m && decide (leftCost w m ≤ target) &&
       decide (rightCost w m + target ≤ w.sum) then (starts w.length m).length
    else 0).foldl max 0

def oneCapacity (w : List Nat) (target : Nat) : Nat :=
  ((List.range (2 ^ w.length)).map fun m =>
    if valid w.length m && decide (leftCost w m ≤ target) then
      (starts w.length m).length
    else 0).foldl max 0

/-- The extra right budget is genuinely necessary in finite dimension. -/
theorem finiteLoss : oneCapacity [1,9,1,9,1,9] 15 = 3 ∧
    fixedCapacity [1,9,1,9,1,9] 15 = 2 := by decide

/-- Exact fixed-phase susceptibility is not monotone on the first half turn. -/
theorem nonmonotoneControl : fixedCapacity [1,9,1,9,1,9] 3 = 3 ∧
    fixedCapacity [1,9,1,9,1,9] 7 = 2 := by decide

theorem upperHalfControl : fixedCapacity [1,9,1,9,1,9] 27 = 3 := by decide

end Bgs.FixedPhaseDoubletSusceptibilityFinite
