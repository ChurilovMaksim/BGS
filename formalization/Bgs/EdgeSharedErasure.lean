import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Symbolic safeguards for the shared erasure time: joint survival, the
strict-threshold inversion, and one shared-safe-stop support bound. These
are finite/order statements, not the physical CLT or a proof of mixing. -/
namespace Bgs.EdgeSharedErasure
open scoped BigOperators

noncomputable def survives (t z : ℝ) : ℝ := if t<z then 1 else 0

/-- Two survival tests of one real flag have the larger threshold, not
independent flags. Holds pointwise, before any choice of probability law. -/
theorem shared_flag (t u z : ℝ) :
    survives t z * survives u z = survives (max t u) z := by
  by_cases ht : t<z <;> by_cases hu : u<z <;>
    simp [survives, ht, hu]

/-- Any finite weighted expectation therefore uses a single survival function. -/
theorem weighted_joint {I : Type*} [Fintype I] (w z : I → ℝ) (t u : ℝ) :
    (∑ i, w i * (survives t (z i)*survives u (z i))) =
      ∑ i, w i * survives (max t u) (z i) := by
  simp only [shared_flag]

/-- Running maxima differ from a uniformly quasi-increasing cocycle by at
most C. These inclusions are what permits inversion of its CLT/MDP rather
than an unjustified application of a functional limit theorem. -/
theorem hitting_bounds (S : ℕ → ℝ) (j : ℕ) (b C : ℝ)
    (quasi : ∀ i ≤ j, S i - C ≤ S j) :
    (S j < b-C → ∀ i ≤ j, S i < b) ∧
    ((∀ i ≤ j, S i < b) → S j < b) := by
  constructor
  · intro hj i hi
    have := quasi i hi
    linarith
  · intro hall
    exact hall j (Nat.le_refl j)

/-- If both first passage clocks are bracketed by the common safe stop
and one additional lag, either clock differs from the other by at most
that lag. The input bracket is the analytic bounded-distortion step. -/
theorem common_safe_stop (d x y u : ℕ) (hx : d≤x) (hy : d≤y)
    (hx' : x≤d+u) (hy' : y≤d+u) : x≤y+u ∧ y≤x+u := by omega

/-- Cleared finite replay: 5/144 differs from 35/1152, 3/256 differs
from 21/2048, and 1/96 differs from 5/768. -/
theorem correlations_not_independent :
    (5:Nat)*1152 ≠35*144 ∧ 3*2048≠21*256 ∧ 1*768≠5*96 ∧
    (3+9+27+81+243+729:Nat)=1092 := by decide

#print axioms shared_flag
#print axioms weighted_joint
#print axioms hitting_bounds
#print axioms common_safe_stop
#print axioms correlations_not_independent
end Bgs.EdgeSharedErasure
