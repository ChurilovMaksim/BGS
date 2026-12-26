import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Abel

open scoped BigOperators

namespace Bgs.BalancedSeamTelescope

variable {ι U S A : Type*} [Fintype ι] [AddCommGroup A]

def seamDefect (σ : Equiv.Perm ι) (u : ι → U) (s : ι → S)
    (P Q : U → S → A) (i : ι) : A :=
  (P (u (σ i)) (s i) - P (u i) (s i)) +
    (Q (u (σ i)) (s i) - Q (u (σ i)) (s (σ i)))

/-- Summing separated leaf defects around any finite permutation
    leaves a sum of the joint potentials, with no cross terms. -/
theorem sum_seam_defect
    (σ : Equiv.Perm ι) (u : ι → U) (s : ι → S)
    (P Q : U → S → A) :
    (∑ i, seamDefect σ u s P Q i) =
      ∑ i, ((P (u (σ i)) (s i) + Q (u (σ i)) (s i)) -
            (P (u i) (s i) + Q (u i) (s i))) := by
  have h : (∑ i, Q (u (σ i)) (s (σ i))) = ∑ i, Q (u i) (s i) :=
    Equiv.sum_comp σ (fun i => Q (u i) (s i))
  simp only [seamDefect, Finset.sum_add_distrib, Finset.sum_sub_distrib, h]
  abel

/-- Subtracting two balanced cyclic sums cancels the diagonal
    joint-potential contribution exactly. -/
theorem sum_seam_difference
    (σ τ : Equiv.Perm ι) (u : ι → U) (s : ι → S)
    (P Q : U → S → A) :
    (∑ i, seamDefect σ u s P Q i) -
      (∑ i, seamDefect τ u s P Q i) =
      ∑ i, ((P (u (σ i)) (s i) + Q (u (σ i)) (s i)) -
            (P (u (τ i)) (s i) + Q (u (τ i)) (s i))) := by
  rw [sum_seam_defect σ u s P Q, sum_seam_defect τ u s P Q]
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib]
  abel

end Bgs.BalancedSeamTelescope
#print axioms Bgs.BalancedSeamTelescope.sum_seam_defect
#print axioms Bgs.BalancedSeamTelescope.sum_seam_difference
