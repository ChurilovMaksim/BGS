import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Nlinarith

theorem phase_ratio_group_identity {G : Type*} [Group G] (A B : G) :
  A * B⁻¹ = A * (A⁻¹ * B)⁻¹ * A⁻¹ := by group

theorem squared_phase_sync (e a b : ℝ) (he : 0 ≤ e) (h : e ≤ a+b) :
  e^2 ≤ 2*(a^2+b^2) := by nlinarith [sq_nonneg (a-b), mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ a+b+e by linarith)]

theorem transpose_defect_margin (n t : ℝ) (hn : 2 ≤ n) (ht : t ≤ n) :
  1 ≤ 2-2*t/n^2 := by
  have hp : 0 < n^2 := by positivity
  have hh : 2*t ≤ n^2 := by nlinarith
  have hdiv : 2*t/n^2 ≤ 1 := (div_le_iff₀ hp).2 (by simpa using hh)
  linarith

#print axioms phase_ratio_group_identity
#print axioms squared_phase_sync
#print axioms transpose_defect_margin
