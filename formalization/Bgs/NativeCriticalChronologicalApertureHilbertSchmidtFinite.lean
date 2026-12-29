import Lean

/-! Finite beam-wise squared norm counting and error telescoping arithmetic only.
The actual local FIO, comb transfer, and logarithmic WKB estimates remain analytic. -/
namespace Bgs.NativeCriticalChronologicalApertureHilbertSchmidtFinite

theorem beamMassUpper (xs : List Nat) (C : Nat)
    (h : ∀ a ∈ xs, a ≤ C) : xs.sum ≤ xs.length*C := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ xs, b ≤ C := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    simp [Nat.add_mul] at hh ⊢
    omega

theorem markedStepError (l e : Nat) :
    l*e+e=(l+1)*e := by simp [Nat.add_mul]

theorem criticalThreshold (n C t : Nat) (h : t*n ≤ C) : n*t ≤ C := by
  simpa [Nat.mul_comm] using h

end Bgs.NativeCriticalChronologicalApertureHilbertSchmidtFinite
#print axioms Bgs.NativeCriticalChronologicalApertureHilbertSchmidtFinite.beamMassUpper
#print axioms Bgs.NativeCriticalChronologicalApertureHilbertSchmidtFinite.markedStepError
