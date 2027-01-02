import Std

namespace Bgs.CriticalRareThresholdFinite

/-- The disagreement domain of two threshold indicators is half-open, even with endpoint atoms. -/
theorem threshold_disagreement_iff (x y t : Int) :
  ((x ≤ t ∧ ¬ y ≤ t) ∨ (y ≤ t ∧ ¬ x ≤ t)) ↔ (min x y ≤ t ∧ t < max x y) := by
  omega

/-- Clipped first-moment budgets can be summed across a finite decomposition without assuming independence. -/
theorem clipping_subadditive (r a b : Nat) : min r (a + b) ≤ min r a + min r b := by omega

theorem clipping_sum (r : Nat) (xs : List Nat) : min r xs.sum ≤ (xs.map (min r)).sum := by
  induction xs with
  | nil => simp
  | cons x ls ih =>
    simp only [List.sum_cons, List.map_cons]
    exact Nat.le_trans (clipping_subadditive r x ls.sum) (Nat.add_le_add_left ih _)

/-- A cleared-denominator two-component linear orthogonal removal, not coordinate masking. -/
def removed (p v : Int × Int) : Int × Int :=
  ((p.1 * p.1 + p.2 * p.2) * v.1 - p.1 * (p.1 * v.1 + p.2 * v.2),
   (p.1 * p.1 + p.2 * p.2) * v.2 - p.2 * (p.1 * v.1 + p.2 * v.2))

theorem removed_orthogonal (p v : Int × Int) :
  p.1 * (removed p v).1 + p.2 * (removed p v).2 = 0 := by
  simp only [removed]
  grind

theorem removing_twice (p v : Int × Int) :
  removed p (removed p v) = ((p.1*p.1+p.2*p.2)*(removed p v).1,
                             (p.1*p.1+p.2*p.2)*(removed p v).2) := by
  change ((p.1*p.1+p.2*p.2)*(removed p v).1 - p.1*(p.1*(removed p v).1+p.2*(removed p v).2),
          (p.1*p.1+p.2*p.2)*(removed p v).2 - p.2*(p.1*(removed p v).1+p.2*(removed p v).2)) = _
  rw [removed_orthogonal]
  simp

#print axioms threshold_disagreement_iff
#print axioms clipping_subadditive
#print axioms clipping_sum
#print axioms removed_orthogonal
#print axioms removing_twice
end Bgs.CriticalRareThresholdFinite
