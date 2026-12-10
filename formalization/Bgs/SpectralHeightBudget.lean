import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith

/-! Arithmetic leaves of the moving-window height theorem: the budget
remaining after truncating the Fejér mass, and the sharp two-node
algebraic threshold. No power-sum analytic or valuation theorem is
formalized here. -/
namespace Bgs.SpectralHeightBudget

theorem fejer_mass {G r M : ℝ} (hr : r ≤ G) (hM : 1 ≤ M) :
    G + 1 ≤ 2 * G * M + 1 - r - 2 * r * (M - 1) := by
  have hh : 0 ≤ (2 * M - 1) * (G - r) :=
    mul_nonneg (by linarith) (sub_nonneg.mpr hr)
  nlinarith only [hh]

theorem two_node_threshold (x : ℝ) (hx : 1 ≤ x) :
    x ≤ (3 + Real.sqrt 5) / 2 ↔ (x - 1)^2 ≤ x := by
  let c : ℝ := (3 + Real.sqrt 5) / 2
  have hroot : c^2 - 3*c + 1 = 0 := by
    have hs : (Real.sqrt (5 : ℝ))^2 = 5 := Real.sq_sqrt (by norm_num)
    dsimp [c]
    nlinarith only [hs]
  have hs : 1 ≤ Real.sqrt (5 : ℝ) := by
    have hp : (Real.sqrt (5 : ℝ))^2 = 5 := Real.sq_sqrt (by norm_num)
    have hn := Real.sqrt_nonneg (5:ℝ)
    by_contra! h
    have hi : (Real.sqrt (5:ℝ))^2 < 1 := by
      nlinarith [mul_nonneg hn (sub_nonneg.mpr (le_of_lt h))]
    linarith
  have hpos : 0 < x + c - 3 := by
    have hstrict : 1 < Real.sqrt (5 : ℝ) := by
      have hp : (Real.sqrt (5 : ℝ))^2 = 5 := Real.sq_sqrt (by norm_num)
      by_contra! hb
      have he : Real.sqrt (5:ℝ) = 1 := le_antisymm hb hs
      rw [he] at hp
      norm_num at hp
    dsimp [c]
    linarith
  have hf : (x - 1)^2 - x = (x-c)*(x+c-3) := by nlinarith only [hroot]
  change x ≤ c ↔ (x - 1)^2 ≤ x
  constructor
  · intro h
    rw [← sub_nonpos, hf]
    exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h) hpos.le
  · intro h
    have hh : (x-c)*(x+c-3) ≤ 0 := by rwa [← hf, sub_nonpos]
    have hn : x - c ≤ 0 := nonpos_of_mul_nonpos_left hh hpos
    exact sub_nonpos.mp hn

#print axioms fejer_mass
#print axioms two_node_threshold
end Bgs.SpectralHeightBudget
