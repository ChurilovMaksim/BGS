import Mathlib.Algebra.Polynomial.SpecificDegree
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.ComputeDegree

/-! A kernel check of the first physical modular Galois witness. At N=3 the
cyclotomic specialization at 13 sends zeta_12 to 2, i to 8, zeta_3 to 3.
We verify both the raw Jacobi evaluations and actual cubic irreducibility.
No Galois/Floquet/Kronecker argument is claimed to be formalized here. -/

namespace Bgs.KickKroneckerCubic

open Polynomial

local instance : Fact (Nat.Prime 13) := ⟨by decide⟩

abbrev F := ZMod 13

/-- Actual inverses of all raw denominators in this residue field. -/
theorem inverse_table : (2:F)*7 = 1 ∧ (2*8:F)*9 = 1 ∧ (10:F)*4 = 1 ∧
    (100:F)*3 = 1 ∧ (200:F)*8 = 1 := by decide

def cs (j : Nat) : F := ((3:F)^(j%3) + 3^((3-j%3)%3))*7
def sn (j : Nat) : F := ((3:F)^(j%3) - 3^((3-j%3)%3))*9
def rad (j : Nat) : F := (1-cs (7*j))*(1+cs j)
def diag (j : Nat) : F := cs (7*j) + rad j*4 + rad j*sn j*3 - 4
def bondSq (j : Nat) : F := (rad (j+2)*8)^2

/-- All independent raw entries in canonical position order. -/
theorem raw : diag 0 = 10 ∧ diag 1 = 7 ∧ diag 2 = 3 ∧
    bondSq 0 = 10 ∧ bondSq 1 = 0 ∧ bondSq 2 = 10 := by decide

/-- The irreducible path begins after the single cut at position 1,
so the path order is 2,0,1. -/
def pathValue (x : F) : F :=
  (x - diag 1) * ((x - diag 0) * (x - diag 2) - bondSq 2) -
  bondSq 0 * (x - diag 2)

noncomputable def cubic : F[X] := X^3 + C 6 * X^2 + C 10 * X + C 7

theorem eval_path (x : F) : cubic.eval x = pathValue x := by
  simp only [cubic, eval_add, eval_pow, eval_mul, eval_C, eval_X]
  exact (by decide : ∀ t : F, t^3 + 6*t^2 + 10*t + 7 = pathValue t) x

theorem irr : Irreducible cubic := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · have h : cubic.natDegree = 3 := by unfold cubic; compute_degree!
    simp [h]
  · intro x
    rw [IsRoot, eval_path]
    exact (by decide : ∀ t : F, pathValue t ≠ 0) x

#print axioms raw
#print axioms eval_path
#print axioms irr

end Bgs.KickKroneckerCubic
