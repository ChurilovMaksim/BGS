import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Finite collision counts and the bin Schur estimate

Labels are distinct even if their spectral phases coincide. The relation is a finite
set of *ordered* label pairs. Geometry is isolated in the hypothesis that distinct
labels in the same bin form a related pair. No simplicity or gap assumption occurs.
-/

namespace Bgs.MarkedCollisionBins

open Finset
open scoped BigOperators

variable {L I : Type*} [DecidableEq L] [DecidableEq I]

/-- Ordered off-diagonal pairs from a label set which occupy the same bin. -/
def sameBinPairs (s : Finset L) (bin : L → I) : Finset (L × L) :=
  s.offDiag.filter (fun p ↦ bin p.1 = bin p.2)

/-- The labels of a finite set lying in one bin. -/
def fiber (s : Finset L) (bin : L → I) (i : I) : Finset L :=
  s.filter (fun x ↦ bin x = i)

omit [DecidableEq L] in
theorem mass (s : Finset L) (bins : Finset I) (bin : L → I)
    (covers : ∀ x ∈ s, bin x ∈ bins) :
    ∑ i ∈ bins, (fiber s bin i).card = s.card :=
  (card_eq_sum_card_fiberwise covers).symm

/-- Exact, ordered-pair identity, not a Cauchy--Schwarz estimate. -/
theorem square_mass (s : Finset L) (bins : Finset I) (bin : L → I)
    (covers : ∀ x ∈ s, bin x ∈ bins) :
    ∑ i ∈ bins, (fiber s bin i).card ^ 2 = s.card + (sameBinPairs s bin).card := by
  have one (v : Finset L) : v.card ^ 2 = v.card + v.offDiag.card := by
    calc
      v.card ^ 2 = (v ×ˢ v).card := by simp [sq]
      _ = (v.diag ∪ v.offDiag).card := by rw [diag_union_offDiag]
      _ = v.card + v.offDiag.card := by
        rw [card_union_of_disjoint (disjoint_diag_offDiag v), diag_card]
  have pcovers : ∀ p ∈ sameBinPairs s bin, bin p.1 ∈ bins := by
    intro p hp
    exact covers _ (mem_offDiag.mp (mem_filter.mp hp).1).1
  have pfiber (i : I) :
      ((sameBinPairs s bin).filter (fun p ↦ bin p.1 = i)) =
      (fiber s bin i).offDiag := by
    ext p
    simp only [sameBinPairs, fiber, mem_filter, mem_offDiag]
    constructor
    · rintro ⟨⟨⟨ha, hb, hn⟩, he⟩, hi⟩
      exact ⟨⟨ha, hi⟩, ⟨hb, he ▸ hi⟩, hn⟩
    · rintro ⟨⟨ha, hi⟩, ⟨hb, hj⟩, hn⟩
      exact ⟨⟨⟨ha, hb, hn⟩, hi.trans hj.symm⟩, hi⟩
  have countp := card_eq_sum_card_fiberwise (f := fun p : L × L ↦ bin p.1) pcovers
  simp only [pfiber] at countp
  simp_rw [one, sum_add_distrib, mass s bins bin covers, ← countp]

/-- The first coordinate counts every label with an outgoing ordered collision
at least once. For a symmetric relation these are exactly all incident labels. -/
theorem bad_card (edges : Finset (L × L)) (s : Finset L)
    (incident : s ⊆ edges.image Prod.fst) : s.card ≤ edges.card :=
  (card_le_card incident).trans card_image_le

theorem bad_square_mass (s : Finset L) (bins : Finset I) (bin : L → I)
    (edges : Finset (L × L)) (covers : ∀ x ∈ s, bin x ∈ bins)
    (incident : s ⊆ edges.image Prod.fst) (close : sameBinPairs s bin ⊆ edges) :
    ∑ i ∈ bins, (fiber s bin i).card ^ 2 ≤ 2 * edges.card := by
  rw [square_mass s bins bin covers, two_mul]
  exact Nat.add_le_add (bad_card edges s incident) (card_le_card close)

/-- If every same-bin ordered pair is close, overcrowding forces close pairs.
No nonempty-bin or division convention is needed in this integer form. -/
theorem pigeonhole (s : Finset L) (bins : Finset I) (bin : L → I)
    (edges : Finset (L × L)) (covers : ∀ x ∈ s, bin x ∈ bins)
    (close : sameBinPairs s bin ⊆ edges) :
    s.card ^ 2 ≤ bins.card * (s.card + edges.card) := by
  calc
    _ = (∑ i ∈ bins, (fiber s bin i).card) ^ 2 := by rw [mass s bins bin covers]
    _ ≤ bins.card * ∑ i ∈ bins, (fiber s bin i).card ^ 2 :=
      sq_sum_le_card_mul_sum_sq
    _ ≤ _ := by
      rw [square_mass s bins bin covers]
      exact Nat.mul_le_mul_left _ (Nat.add_le_add_left (card_le_card close) _)

omit [DecidableEq I] in
/-- Finite real Schur estimate. The matrix need not be symmetric and the
weights need not be positive: positivity is required of the kernel only. -/
theorem schur (bins : Finset I) (w : I → I → ℝ) (x : I → ℝ) (C : ℝ)
    (hpos : ∀ i ∈ bins, ∀ j ∈ bins, 0 ≤ w i j)
    (hr : ∀ i ∈ bins, ∑ j ∈ bins, w i j ≤ C)
    (hc : ∀ j ∈ bins, ∑ i ∈ bins, w i j ≤ C) :
    ∑ i ∈ bins, ∑ j ∈ bins, w i j * x i * x j ≤ C * ∑ i ∈ bins, (x i)^2 := by
  have hline (i j : I) (hi : i ∈ bins) (hj : j ∈ bins) :
      w i j * x i * x j ≤ (w i j * (x i)^2 + w i j * (x j)^2)/2 := by
    have hh := mul_nonneg (hpos i hi j hj) (sq_nonneg (x i - x j))
    nlinarith only [hh]
  have row : (∑ i ∈ bins, ∑ j ∈ bins, w i j * (x i)^2) ≤
      C * ∑ i ∈ bins, (x i)^2 := by
    rw [mul_sum]
    apply sum_le_sum
    intro i hi
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (hr i hi) (sq_nonneg _)
  have col : (∑ i ∈ bins, ∑ j ∈ bins, w i j * (x j)^2) ≤
      C * ∑ j ∈ bins, (x j)^2 := by
    rw [sum_comm, mul_sum]
    apply sum_le_sum
    intro j hj
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (hc j hj) (sq_nonneg _)
  calc
    _ ≤ ∑ i ∈ bins, ∑ j ∈ bins, (w i j * (x i)^2 + w i j * (x j)^2)/2 :=
      sum_le_sum (fun i hi ↦ sum_le_sum (fun j hj ↦ hline i j hi hj))
    _ ≤ _ := by
      simp only [← sum_div, sum_add_distrib]
      linarith only [row, col]

#print axioms square_mass
#print axioms bad_card
#print axioms bad_square_mass
#print axioms pigeonhole
#print axioms schur

end Bgs.MarkedCollisionBins
