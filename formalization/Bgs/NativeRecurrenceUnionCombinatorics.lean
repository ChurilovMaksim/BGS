import Mathlib

/-!
# Exact finite recurrence budgets and truncated signed inclusion-exclusion

Elementary components of the inverse-logarithmic all-fixed-lag recurrence
theorems: per-family disjoint label counting and exact truncation of a
weighted signed union. The propagator bounds, character masks, choice of
shrinking threshold, and the canonical BGS limit are not formalized here.
-/

set_option autoImplicit false

namespace Bgs.NativeRecurrenceUnionCombinatorics

open scoped BigOperators

/-- A family of labels selected by a common lower occupation threshold.
The path dates need not be consecutive and the labels may be optional
(e.g. use an option type for the unmarked label). -/
theorem highFiberBudget {D I : Type*} [Fintype I] [DecidableEq I]
    (s : Finset D) (f : D → I) (h : ℕ) (selected : Finset I)
    (heavy : ∀ i ∈ selected, h ≤ (s.filter (fun x => f x = i)).card) :
    selected.card * h ≤ s.card := by
  classical
  calc
    selected.card * h = ∑ i ∈ selected, h := by simp [nsmul_eq_mul]
    _ ≤ ∑ i ∈ selected, (s.filter (fun x => f x = i)).card :=
      Finset.sum_le_sum heavy
    _ ≤ ∑ i : I, (s.filter (fun x => f x = i)).card :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun _ _ _ => Nat.zero_le _)
    _ = s.card := (Finset.card_eq_sum_card_fiberwise
      (s := s) (t := Finset.univ) (f := f)
      (fun x _ => Finset.mem_univ (f x))).symm

/-- Combine per-family occupation budgets without double-counting labels
from distinct mark families. -/
theorem totalFamilyBudget {F I : Type*} [Fintype F] [DecidableEq F]
    (events : Finset (F × I)) (m h : ℕ)
    (budget : ∀ f : F, (events.filter (fun e => e.1 = f)).card * h ≤ m) :
    events.card * h ≤ Fintype.card F * m := by
  classical
  have hcard := Finset.card_eq_sum_card_fiberwise
    (s := events) (t := Finset.univ) (f := fun e : F × I => e.1)
    (fun e _ => Finset.mem_univ e.1)
  calc
    events.card * h = (∑ f : F, (events.filter (fun e => e.1 = f)).card) * h := by
      rw [hcard]
    _ = ∑ f : F, (events.filter (fun e => e.1 = f)).card * h := by
      rw [Finset.sum_mul]
    _ ≤ ∑ f : F, m := Finset.sum_le_sum (fun f _ => budget f)
    _ = Fintype.card F * m := by simp [nsmul_eq_mul]

/-- A powerset term above the pathwise support budget is exactly zero.
The statement uses only multiplication, not positivity or Boolean input. -/
theorem largeSubsetProductZero {I R : Type*} [CommRing R] [DecidableEq R]
    (s t : Finset I) (b : I → R) (K : ℕ)
    (ht : t ⊆ s) (budget : (s.filter (fun i => b i ≠ 0)).card ≤ K)
    (large : K < t.card) :
    ∏ i ∈ t, b i = 0 := by
  classical
  by_contra hn
  have hsub : t ⊆ s.filter (fun i => b i ≠ 0) := by
    intro i hi
    apply Finset.mem_filter.mpr
    refine ⟨ht hi, ?_⟩
    intro hz
    exact hn (Finset.prod_eq_zero hi hz)
  exact (not_lt_of_ge ((Finset.card_le_card hsub).trans budget)) large

/-- The exact complement expansion truncates at the support budget.
For Boolean indicators this is inclusion-exclusion at the correct degree. -/
theorem truncatedComplement {I R : Type*} [CommRing R] [DecidableEq R]
    (s : Finset I) (b : I → R) (K : ℕ)
    (budget : (s.filter (fun i => b i ≠ 0)).card ≤ K) :
    (∏ i ∈ s, (1 - b i)) =
      ∑ t ∈ s.powerset.filter (fun t => t.card ≤ K),
        (-1 : R)^t.card * ∏ i ∈ t, b i := by
  classical
  calc
    _ = ∑ t ∈ s.powerset, (-1 : R)^t.card * ∏ i ∈ t, b i := by
      simpa using (Finset.prod_sub (fun _ : I => (1 : R)) b s)
    _ = _ := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro t ht hnot
      have hlarge : K < t.card := by
        by_contra! hh
        exact hnot (Finset.mem_filter.mpr ⟨ht, hh⟩)
      rw [largeSubsetProductZero s t b K (Finset.mem_powerset.mp ht) budget hlarge, mul_zero]

/-- Signed weights are carried through the exact finite expansion.
No absolute value or nonnegative comparison is used. For Boolean b this
is the pathwise truncated complement, with all intersections kept once. -/
theorem weightedTruncatedComplement {Path I R : Type*} [CommRing R] [DecidableEq R]
    (paths : Finset Path) (s : Finset I) (w : Path → R) (b : Path → I → R)
    (K : ℕ) (budget : ∀ p ∈ paths, (s.filter (fun i => b p i ≠ 0)).card ≤ K) :
    (∑ p ∈ paths, w p * ∏ i ∈ s, (1 - b p i)) =
      ∑ t ∈ s.powerset.filter (fun t => t.card ≤ K),
        (-1 : R)^t.card * (∑ p ∈ paths, w p * ∏ i ∈ t, b p i) := by
  classical
  calc
    _ = ∑ p ∈ paths, ∑ t ∈ s.powerset.filter (fun t => t.card ≤ K),
        w p * ((-1 : R)^t.card * ∏ i ∈ t, b p i) := by
      apply Finset.sum_congr rfl
      intro p hp
      rw [truncatedComplement s (b p) K (budget p hp), Finset.mul_sum]
    _ = ∑ t ∈ s.powerset.filter (fun t => t.card ≤ K),
        ∑ p ∈ paths, w p * ((-1 : R)^t.card * ∏ i ∈ t, b p i) := by
      rw [Finset.sum_comm]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro t _
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro p _
      ring

#print axioms highFiberBudget
#print axioms totalFamilyBudget
#print axioms largeSubsetProductZero
#print axioms truncatedComplement
#print axioms weightedTruncatedComplement

end Bgs.NativeRecurrenceUnionCombinatorics

