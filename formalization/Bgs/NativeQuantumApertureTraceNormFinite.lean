import Lean

/-! Exact finite positive-spectrum threshold mass and trace-distance arithmetic.
The actual operator/Egorov and Gaussian Schur estimates remain analytic. -/
namespace Bgs.NativeQuantumApertureTraceNormFinite

theorem positiveThresholdMass (xs : List Nat) (t : Nat)
    (h : ∀ a ∈ xs, t ≤ a) : xs.length*t ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ xs, t ≤ b := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    simp [Nat.add_mul] at hh ⊢
    omega

theorem rankOneDistanceNumerator (N q : Nat) :
    (N-q)+(N-q)=2*(N-q) := by omega

theorem frameTraceNumerator (N : Nat) : N*1=N := by simp

theorem chronologicalCount (l m : Nat) (h : l-1 ≤ m) :
    m-(l-1)+(l-1)=m := by omega

end Bgs.NativeQuantumApertureTraceNormFinite
#print axioms Bgs.NativeQuantumApertureTraceNormFinite.positiveThresholdMass
#print axioms Bgs.NativeQuantumApertureTraceNormFinite.rankOneDistanceNumerator
