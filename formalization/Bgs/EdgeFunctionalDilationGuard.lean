import Mathlib.Algebra.Star.Basic
import Mathlib.Tactic

/-! Finite algebraic guards for common functional dilation and periodic rank.
No physical dynamics, unitary calculus, or asymptotic law is formalized here. -/

namespace Bgs.EdgeFunctionalDilationGuard

theorem isometry_pair_defect {R : Type*} [Ring R] [StarRing R]
    (A B : R) (hA : star A * A = 1) (hB : star B * B = 1) :
    star (A - B) * (A - B) = 2 - star A * B - star B * A := by
  simp only [star_sub, sub_mul, mul_sub, hA, hB]
  rw [← one_add_one_eq_two]
  abel

theorem periodic_grid_from_pell (a b : ℤ) (h : a^2 - 2*b^2 = 1) :
    (2*b) ∣ (a^2+2*b^2-1) ∧ (2*b) ∣ (4*a*b) ∧ (2*b) ∣ (2*a*b) := by
  constructor
  · refine ⟨2*b, ?_⟩
    nlinarith
  · constructor
    · exact ⟨2*a, by ring⟩
    · exact ⟨a, by ring⟩

#print axioms isometry_pair_defect
#print axioms periodic_grid_from_pell

end Bgs.EdgeFunctionalDilationGuard
