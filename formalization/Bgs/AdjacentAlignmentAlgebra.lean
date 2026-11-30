import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-!
Finite algebra for the two adjacent coordinate alignments. For a unitary
matrix with entries `u` and conjugate entries `v`, the second equality
mask is exactly right multiplication by the shifted equality projector.
This does not formalize operator bounds, the anchor count, or the
Heisenberg asymptotic.
-/

namespace Bgs.AdjacentAlignmentAlgebra

open scoped BigOperators

variable {I R : Type*} [Fintype I] [DecidableEq I] [CommRing R]

def pairKernel (u v : I → I → R) : (I × I) → (I × I) → R :=
  fun x y => u x.1 y.1 * v x.2 y.2

def shiftedProjector (u v : I → I → R) : (I × I) → (I × I) → R :=
  fun x y => if x.2 = y.2 then v x.2 x.1 * u y.2 y.1 else 0

def compose (a b : (I × I) → (I × I) → R) (x y : I × I) : R :=
  ∑ p, ∑ q, a x (p, q) * b (p, q) y

/-- The shifted equality inserts precisely the scalar mask `x₁=y₂`.
Only finite row orthogonality of the two companion kernels is required. -/
theorem shifted_eq_entry (u v : I → I → R)
    (h : ∀ a d : I, (∑ p, u a p * v d p) = if a = d then 1 else 0)
    (a b c d : I) :
    compose (pairKernel u v) (shiftedProjector u v) (a,b) (c,d) =
      if a = d then pairKernel u v (a,b) (c,d) else 0 := by
  classical
  simp only [compose, pairKernel, shiftedProjector, mul_ite, mul_zero,
    Finset.sum_ite_eq', Finset.mem_univ, if_true]
  calc
    (∑ p : I, u a p * v b d * (v d p * u d c)) =
        (∑ p : I, u a p * v d p) * (u d c * v b d) := by
      rw [Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro p _
      ac_rfl
    _ = _ := by
      rw [h]
      by_cases had : a = d
      · subst d
        simp
      · simp [had]

/-- Ordinary equality/mismatch is a column mask on the already shifted
kernel. In particular the two tests can be imposed in the indicated order. -/
theorem joint_eq_entry (u v : I → I → R)
    (h : ∀ a d : I, (∑ p, u a p * v d p) = if a = d then 1 else 0)
    (a b c d : I) :
    (if c = d then compose (pairKernel u v) (shiftedProjector u v) (a,b) (c,d)
      else 0) =
      if a = d ∧ c = d then pairKernel u v (a,b) (c,d) else 0 := by
  rw [shifted_eq_entry u v h]
  by_cases hac : a = d <;> by_cases hcd : c = d <;> simp [hac, hcd]

#print axioms shifted_eq_entry
#print axioms joint_eq_entry

end Bgs.AdjacentAlignmentAlgebra
