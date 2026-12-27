import Std

/-! Exact finite combinatorial kernels of the occupancy argument.  No Taylor,
functional-calculus, trace-norm or limiting UI theorem is formalized here. -/
namespace Bgs.StaticExteriorOccupancyGuard

/-- Distinct eigenlabels and invertible rotation give a partial matching
on both the source and target indices, including a repeated difference. -/
theorem carrier_incidence {A B : Type} (l : A → B) (rot : B → B)
    (il : ∀ {i j}, l i = l j → i = j)
    (ir : ∀ {i j}, rot i = rot j → i = j) (a b c : A) :
    (l a = rot (l b) → l a = rot (l c) → b = c) ∧
    (l b = rot (l a) → l c = rot (l a) → b = c) := by
  constructor
  · intro hb hc; apply il; apply ir; exact hb.symm.trans hc
  · intro hb hc; apply il; exact hb.trans hc.symm

/-- Fine-to-coarse assignment: at least half the points in one coarse cell. -/
theorem heavy_cell (k n m N : Nat) (h : 64*N < k*m) (ha : k ≤ 2*n) :
    32*N < n*m := by
  have hh := Nat.mul_le_mul_right m ha
  rw [Nat.mul_assoc] at hh
  omega

/-- After clearing factors, density at least n/4 minus centering 4N/M
is at least n/8 at a qualifying coarse cell. -/
theorem centered_surplus (nm N g : Int) (hc : 32*N ≤ nm)
    (hf : nm - 16*N ≤ 4*g) : nm ≤ 8*g := by omega

/-- Upper bound by squaring the total number assigned to a single cell. -/
theorem cell_squares (xs : List Nat) :
    (xs.map (fun x => x*x)).sum ≤ xs.sum * xs.sum := by
  induction xs with
  | nil => simp
  | cons a t ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega

private def smallSquares (c : Nat) : List Nat → Nat
 | [] => 0
 | x :: r => (if x ≤ c then x*x else 0) + smallSquares c r

/-- Bounded-cell squared mass is at most cutoff times the point count. -/
theorem small_cells (c : Nat) (xs : List Nat) : smallSquares c xs ≤ c*xs.sum := by
  induction xs with
  | nil => simp [smallSquares]
  | cons a t ih =>
    simp only [smallSquares, List.sum_cons, Nat.mul_add]
    split <;> rename_i h
    · exact Nat.add_le_add (Nat.mul_le_mul_right a h) ih
    · omega

/-- Sharp constants after local Parseval and the geometric multiplicity sum. -/
theorem dyadic_budget (E T U : Nat) (h : T ≤ 2048*U) (g : U ≤ 2*E) :
    T ≤ 4096*E := by omega
end Bgs.StaticExteriorOccupancyGuard

#print axioms Bgs.StaticExteriorOccupancyGuard.carrier_incidence
#print axioms Bgs.StaticExteriorOccupancyGuard.heavy_cell
#print axioms Bgs.StaticExteriorOccupancyGuard.centered_surplus
#print axioms Bgs.StaticExteriorOccupancyGuard.cell_squares
#print axioms Bgs.StaticExteriorOccupancyGuard.small_cells
#print axioms Bgs.StaticExteriorOccupancyGuard.dyadic_budget
