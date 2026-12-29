import Lean

/-! Exact integer-scaled finite bookkeeping for the reconstructed radial void
budget. The convex minorant, analytic rank inequality, and asymptotic Fourier
compactness are not formalized. This source is uncompiled in the current
environment (no Lean executable); mandatory Lean CI is still required. -/
namespace Bgs.NativeRadialVoidBudgetFinite

theorem sumAdjusted (xs : List (Int × Int)) (c : Int) :
    (xs.map (fun p => p.1 - c * p.2)).sum =
      (xs.map Prod.fst).sum - c * (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih, Int.mul_add]
    omega

-- When the total rank displacement is zero, the tangent contribution cancels.
theorem cancelRankTangent (xs : List (Int × Int)) (c : Int)
    (h : (xs.map Prod.snd).sum = 0) :
    (xs.map (fun p => p.1 - c * p.2)).sum =
      (xs.map Prod.fst).sum := by
  rw [sumAdjusted, h, Int.mul_zero, Int.sub_zero]

theorem sumMinorant (xs : List (Int × Int))
    (h : ∀ p ∈ xs, p.1 ≤ p.2) :
    (xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (by intro p hp; exact h p (by simp [hp]))
    simpa using Int.add_le_add hx ht

-- Pair counting can be charged with an ignored remainder without a negative
-- contribution from the omitted part.
theorem remainderBudget (near far ignored : Nat) :
    near ≤ far → near + ignored ≤ far + ignored := by omega

end Bgs.NativeRadialVoidBudgetFinite
