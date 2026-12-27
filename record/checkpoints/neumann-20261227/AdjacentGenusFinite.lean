import Std
import Std.Tactic

/-! Core-only exact kernels for adjacent-genus positivity. The graph
first-upward path factorization and imported coefficient bound are hypotheses;
this is not a formalization of Nissim's graph theory or real asymptotics. -/
namespace Bgs.AdjacentGenusFinite

/-- A row of nonnegative natural matrix weights, represented as a list
of weights paired with a label. -/
def rowDot {α : Type} (row : List (Nat × α)) (f : α → Nat) : Nat :=
  (row.map fun q => q.1 * f q.2).sum

theorem rowDotMonotone {α : Type} (row : List (Nat × α))
    (f g : α → Nat) (h : ∀ a, f a ≤ g a) : rowDot row f ≤ rowDot row g := by
  induction row with
  | nil => simp [rowDot]
  | cons q qs ih =>
      simp only [rowDot, List.map_cons, List.sum_cons] at *
      exact Nat.add_le_add (Nat.mul_le_mul_left q.1 (h q.2)) ih

theorem rowDotScale {α : Type} (row : List (Nat × α))
    (f : α → Nat) (c : Nat) :
    rowDot row (fun a => c*f a) = c*rowDot row f := by
  induction row with
  | nil => simp [rowDot]
  | cons q qs ih =>
      simp only [rowDot, List.map_cons, List.sum_cons] at *
      rw [ih, Nat.mul_add]
      ac_rfl

def applyKernel {α : Type} (row : α → List (Nat × α)) (f : α → Nat) : α → Nat :=
  fun a => rowDot (row a) f

def genus {α : Type} (row : α → List (Nat × α)) (p0 : α → Nat) : Nat → α → Nat
  | 0 => p0
  | g + 1 => applyKernel row (genus row p0 g)

/-- Any positive integer kernel preserving a one-step majorant preserves it
at every adjacent genus. Using a real source constant is unnecessary for
this exact finite kernel; a larger integer ceiling suffices. -/
theorem adjacentMajorant {α : Type} (row : α → List (Nat × α))
    (p0 : α → Nat) (c : Nat)
    (h : ∀ a, applyKernel row p0 a ≤ c*p0 a) :
    ∀ g a, genus row p0 (g+1) a ≤ c*genus row p0 g a := by
  intro g
  induction g with
  | zero => exact h
  | succ g ih =>
      intro a
      change rowDot (row a) (genus row p0 (g+1)) ≤
        c*rowDot (row a) (genus row p0 g)
      calc
        rowDot (row a) (genus row p0 (g+1)) ≤
            rowDot (row a) (fun b => c*genus row p0 g b) :=
              rowDotMonotone _ _ _ ih
        _ = c*rowDot (row a) (genus row p0 g) := rowDotScale _ _ _

#print axioms rowDotMonotone
#print axioms rowDotScale
#print axioms adjacentMajorant
end Bgs.AdjacentGenusFinite
