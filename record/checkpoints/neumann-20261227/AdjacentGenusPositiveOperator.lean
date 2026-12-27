import Std
/-! General finite positive-row operator arithmetic for the adjacent-genus
bound. This proves positivity propagation only; the graph recurrence and
Nissim's numerical estimate are mathematical external/structural inputs. -/
namespace Bgs.AdjacentGenus

def rowApply (f : Nat → Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (a,j)::xs => a*f j + rowApply f xs

theorem row_mono (f g : Nat → Nat) (h : ∀ j, f j ≤ g j)
    (xs : List (Nat × Nat)) : rowApply f xs ≤ rowApply g xs := by
  induction xs with
  | nil => simp [rowApply]
  | cons p xs ih =>
    rcases p with ⟨a,j⟩
    exact Nat.add_le_add (Nat.mul_le_mul_left a (h j)) ih

theorem row_scale (f : Nat → Nat) (c : Nat)
    (xs : List (Nat × Nat)) : rowApply (fun j => c*f j) xs = c*rowApply f xs := by
  induction xs with
  | nil => simp [rowApply]
  | cons p xs ih =>
    rcases p with ⟨a,j⟩
    simp only [rowApply,ih,Nat.mul_add]
    rw [← Nat.mul_assoc, Nat.mul_comm a c, Nat.mul_assoc]

def op (K : Nat → List (Nat × Nat)) (f : Nat → Nat) (i : Nat) : Nat :=
  rowApply f (K i)

def pg (K : Nat → List (Nat × Nat)) (p0 : Nat → Nat) : Nat → Nat → Nat
  | 0 => p0
  | g+1 => op K (pg K p0 g)

theorem adjacent (K : Nat → List (Nat × Nat)) (p0 : Nat → Nat) (c : Nat)
    (h : ∀ i, op K p0 i ≤ c*p0 i) :
    ∀ g i, pg K p0 (g+1) i ≤ c*pg K p0 g i := by
  intro g
  induction g with
  | zero => exact h
  | succ g ih =>
    intro i
    change rowApply (pg K p0 (g+1)) (K i) ≤ c*rowApply (pg K p0 g) (K i)
    calc
      _ ≤ rowApply (fun j => c*pg K p0 g j) (K i) :=
        row_mono (pg K p0 (g+1)) (fun j => c*pg K p0 g j) ih (K i)
      _ = _ := row_scale (pg K p0 g) c (K i)

end Bgs.AdjacentGenus
#print axioms Bgs.AdjacentGenus.row_mono
#print axioms Bgs.AdjacentGenus.row_scale
#print axioms Bgs.AdjacentGenus.adjacent

