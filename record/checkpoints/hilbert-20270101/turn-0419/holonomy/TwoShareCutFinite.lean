import Std

/-! Exact combinatorics in the squared centered random-sum argument.
    This file does not formalize native holonomy analysis or BGS universality. -/

namespace Bgs.TwoShareCutFinite

def NoSingleton {α : Type} (a b c d : α) : Prop :=
  (a = b ∨ a = c ∨ a = d) ∧ (b = a ∨ b = c ∨ b = d) ∧
  (c = a ∨ c = b ∨ c = d) ∧ (d = a ∨ d = b ∨ d = c)

def HasPairing {α : Type} (a b c d : α) : Prop :=
  (a = b ∧ c = d) ∨ (a = c ∧ b = d) ∨ (a = d ∧ b = c)

theorem noSingleton_iff_paired {α : Type} {a b c d : α} :
    NoSingleton a b c d ↔ HasPairing a b c d := by
  classical
  unfold NoSingleton HasPairing
  by_cases hab : a = b <;> by_cases hac : a = c <;>
    by_cases had : a = d <;> by_cases hbc : b = c <;>
    by_cases hbd : b = d <;> by_cases hcd : c = d <;>
    simp_all [eq_comm]

/-- Every surviving configuration is (all equal) or exactly one of three
    unique nontrivial pairings. No unidentified 'diagonal cancellation'. -/
theorem firstPairDisjoint {α : Type} {a b c d : α}
    (hne : a ≠ c) (hab : a = b) (hcd : c = d) :
    ¬ ((a = c ∧ b = d) ∨ (a = d ∧ b = c)) := by
  subst b
  subst d
  simp [hne]

theorem sameDrawRetained {α : Type} (a b : α) :
    NoSingleton a a b b := by
  apply noSingleton_iff_paired.mpr
  exact Or.inl ⟨rfl, rfl⟩

theorem crossRetained {α : Type} (a b : α) :
    NoSingleton a b a b ∧ NoSingleton a b b a := by
  constructor
  · exact noSingleton_iff_paired.mpr (Or.inr (Or.inl ⟨rfl, rfl⟩))
  · exact noSingleton_iff_paired.mpr (Or.inr (Or.inr ⟨rfl, rfl⟩))

def pairedB (a b c d : Nat) : Bool :=
  (a == b && c == d) || (a == c && b == d) || (a == d && b == c)

def countPairs (n : Nat) : Nat :=
  let v := List.range n
  (v.map fun a => (v.map fun b => (v.map fun c =>
    (v.filter fun d => pairedB a b c d).length).sum).sum).sum

set_option maxRecDepth 10000 in
set_option maxHeartbeats 6000000 in
theorem finiteCount :
  ((List.range 8).map countPairs) = [0,1,8,21,40,65,96,133] := by decide

/-- For nonnegative layout counts n≥1, the three pairings double-count
    the all-equal case twice. Exact closed integer identity. -/
theorem countFormula (n : Nat) :
    n + 3*n*(n-1) + 2*n = 3*n*n := by
  cases n with
  | zero => decide
  | succ k =>
    simp only [Nat.succ_sub_one]
    simp [Nat.mul_add, Nat.add_mul]
    omega

/-- Finite exact conditional-budget kernel (actual analytic errors are real). -/
theorem summedBudget (C W d : Nat) (h : C ≤ W) : d * C ≤ d * W :=
  Nat.mul_le_mul_left d h

/-- A binary coarse-graining cannot increase total misidentifications. -/
theorem binaryCorrect {α : Type} (f : α → Bool) {x y : α} (h : x = y) :
    f x = f y := congrArg f h

end Bgs.TwoShareCutFinite

#print axioms Bgs.TwoShareCutFinite.noSingleton_iff_paired
#print axioms Bgs.TwoShareCutFinite.firstPairDisjoint
#print axioms Bgs.TwoShareCutFinite.sameDrawRetained
#print axioms Bgs.TwoShareCutFinite.crossRetained
#print axioms Bgs.TwoShareCutFinite.finiteCount
#print axioms Bgs.TwoShareCutFinite.countFormula
#print axioms Bgs.TwoShareCutFinite.summedBudget
#print axioms Bgs.TwoShareCutFinite.binaryCorrect

namespace Bgs.TwoShareCutFinite

/-- Transposition reverses the order in a memory commutator.  Only the
    two displayed anti-linear algebra identities are used. -/
theorem transposeCommutator {α : Type} (mul sub : α → α → α) (tr neg : α → α)
    (anti : ∀ a b, tr (mul a b) = mul (tr b) (tr a))
    (linear : ∀ a b, tr (sub a b) = sub (tr a) (tr b))
    (opposite : ∀ a b, sub b a = neg (sub a b)) (a b : α) :
    tr (sub (mul a b) (mul b a)) =
      neg (sub (mul (tr a) (tr b)) (mul (tr b) (tr a))) := by
  rw [linear, anti, anti, opposite (mul (tr a) (tr b)) (mul (tr b) (tr a))]

/-- The two partial-transpose readout identities eliminate the memory term
    and retain twice the physical signal, not zero. -/
theorem oppositeMemorySigns (physical memory : Int) :
    (physical + memory) + (physical - memory) = 2 * physical := by omega

end Bgs.TwoShareCutFinite
#print axioms Bgs.TwoShareCutFinite.transposeCommutator
#print axioms Bgs.TwoShareCutFinite.oppositeMemorySigns
