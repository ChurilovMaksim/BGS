import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Finite algebraic cores for the coherent marked scalar-return jet.
The analytic and Lindemann–Weierstrass transfer steps are not encoded here. -/

namespace Bgs.MarkedReturnGridRigidity

open scoped InnerProductSpace

/-- The averaged two signed shifts retain a *negative* odd-Hessian norm
term in the second intensity coefficient, on every real Hilbert space. -/
theorem symmetric_jet {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (x h b : E) :
    ‖x‖^2 - (‖x-h+b‖^2 + ‖x-h-b‖^2)/2 =
      2 * ⟪x,h⟫_ℝ - ‖h‖^2 - ‖b‖^2 := by
  rw [norm_add_sq_real (x-h) b, norm_sub_sq_real (x-h) b, norm_sub_sq_real x h]
  ring

/-- The two-step Pell update (u,v) ↦ (3u−4v,3v−2u) intertwines the
odd-word rational shifts with the actual transposed cat. -/
theorem odd_shift_step (u v t : ℚ) :
    ((3*u-4*v)/(2*t), -(3*v-2*u)/(2*t)) =
      (3*(u/(2*t))+4*(-v/(2*t)), 2*(u/(2*t))+3*(-v/(2*t))) := by
  apply Prod.ext <;> dsimp <;> ring

/-- The even-word denominator has the extra factor two in its momentum coordinate. -/
theorem even_shift_step (u v t : ℚ) :
    ((3*v-2*u)/(2*t), -(3*u-4*v)/(4*t)) =
      (3*(v/(2*t))+4*(-u/(4*t)), 2*(v/(2*t))+3*(-u/(4*t))) := by
  by_cases ht : t = 0
  · simp [ht]
  · apply Prod.ext <;> dsimp <;> field_simp <;> ring

/-- After two index steps the geometric denominator gains a factor five. -/
private theorem two_step (m : ℕ) (hm : 1 ≤ m)
    (h : 40*52000*m < 5^(m/2)) : 40*52000*(m+2) < 5^((m+2)/2) := by
  rw [show (m+2)/2=m/2+1 by omega, pow_succ]
  omega

/-- Uniform floor-sensitive endpoint budget; stated with integers to avoid
rounding in 52000*m/5^floor(m/2) < 0.025. -/
theorem all_jet_errors_small (m : ℕ) : 23 ≤ m → 40*52000*m < 5^(m/2) := by
  induction m using Nat.strong_induction_on with
  | h m ih =>
    intro hm
    by_cases h23 : m=23
    · subst m; decide
    by_cases h24 : m=24
    · subst m; decide
    have hg : 23 ≤ m-2 := by omega
    have hh := two_step (m-2) (by omega) (ih (m-2) (by omega) hg)
    simpa only [show m-2+2=m by omega] using hh

#print axioms symmetric_jet
#print axioms odd_shift_step
#print axioms even_shift_step
#print axioms all_jet_errors_small

end Bgs.MarkedReturnGridRigidity
