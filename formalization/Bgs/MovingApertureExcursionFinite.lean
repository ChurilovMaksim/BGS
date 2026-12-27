import Std.Tactic

/-! Finite additive budget and affine seam kernels. They do not prove the
physical holonomy norm estimate, real-centre support separation, or analytic gap. -/
namespace Bgs.MovingApertureExcursionFinite

theorem shiftedSeam (l0 lm p0 pm k : Int) (hp : pm - p0 = k) :
    lm + pm = l0 + p0 ↔ lm = l0 - k := by omega

theorem adjointLossTelescope (a b c : Nat) (hab : b ≤ a) (hbc : c ≤ b) :
    a - c = (a - b) + (b - c) := by omega

/-- Aggregate the loss lower bound on disjoint windows; no independence is used. -/
theorem lowerBudget (loss : List Nat) (d : Nat)
    (h : ∀ x ∈ loss, d ≤ x) : loss.length * d ≤ loss.sum := by
  induction loss with
  | nil => simp
  | cons x xs ih =>
    have hx : d ≤ x := h x (by simp)
    have hxs : ∀ y ∈ xs, d ≤ y := by
      intro y hy
      exact h y (by simp [hy])
    have hi := ih hxs
    simp only [List.length_cons, List.sum_cons, Nat.succ_mul]
    omega

/-- Nonzero labelled drift cannot remain after an exactly closing seam. -/
theorem closingResidual (a b r s : Int) (h : a - b = r) (g : a = b + s) : r = s := by omega

#print axioms shiftedSeam
#print axioms adjointLossTelescope
#print axioms lowerBudget
#print axioms closingResidual
end Bgs.MovingApertureExcursionFinite
