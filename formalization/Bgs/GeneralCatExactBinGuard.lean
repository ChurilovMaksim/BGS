import Lean.Elab.Tactic.Omega

namespace Bgs.GeneralCatExactBin

/-- Additive counting after assigning each history its single force bin. -/
def oneMass {α : Type u} [DecidableEq α] (j : α) : List (α × Nat) → Nat
 | [] => 0
 | (k,w) :: xs => (if k=j then w else 0) + oneMass j xs

def allMass {α : Type u} [DecidableEq α] : List α → List (α × Nat) → Nat
 | [], _ => 0
 | j :: js, xs => oneMass j xs + allMass js xs

def total {α : Type u} : List (α × Nat) → Nat
 | [] => 0
 | (_,w)::xs => w + total xs

theorem single_history {α : Type u} [DecidableEq α] (js : List α) (k : α)
    (w : Nat) (xs : List (α × Nat)) :
    allMass js ((k,w)::xs) = js.count k * w + allMass js xs := by
  induction js with
  | nil => simp [allMass]
  | cons j js ih =>
    by_cases h : k=j
    · subst j
      simp [allMass, oneMass, ih, Nat.add_mul]
      omega
    · have h' : j≠k := Ne.symm h
      simp [allMass, oneMass, ih, h, h',
        Nat.add_assoc, Nat.add_comm]

/-- No cardinality-of-the-tag-space factor is present in the disjoint-history sum. -/
theorem disjoint_bin_budget {α : Type u} [DecidableEq α] (js : List α)
    (hw : ∀ a, js.count a ≤ 1) (xs : List (α × Nat)) : allMass js xs ≤ total xs := by
  induction xs with
  | nil =>
    have zero : ∀ ks : List α, allMass ks [] = 0 := by
      intro ks; induction ks with
      | nil => rfl
      | cons j tl ih => simp [allMass,oneMass,ih]
    simp [zero,total]
  | cons v xs ih =>
    rcases v with ⟨k,w⟩
    rw [single_history]
    have hdr := Nat.mul_le_mul_right w (hw k)
    simp [total] at *
    omega

/-- Fixed-kernel modular force after simultaneous translation: the
two color contributions enter with opposite signs. -/
theorem force_cancellation (x y left right t : Int) :
    t*(x-y)-left-right = t*x-t*y-left-right := by
  simp [Int.mul_sub]

/-- Explicit prime resonant Smith example: a general cat need not yield a square. -/
theorem trace_three_clock_two : (7 : Int)*(-2)-(-3)*3 = -5 := by decide

end Bgs.GeneralCatExactBin

#print axioms Bgs.GeneralCatExactBin.single_history
#print axioms Bgs.GeneralCatExactBin.disjoint_bin_budget
#print axioms Bgs.GeneralCatExactBin.force_cancellation
#print axioms Bgs.GeneralCatExactBin.trace_three_clock_two
