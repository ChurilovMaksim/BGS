import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Complex.BigOperators
import Mathlib.Tactic

/-! The finite two-harmonic disk bound. The stationary realization theorem and the converse
from chords of the unit disk are not formalized here. -/

open scoped BigOperators

namespace Bgs.BraggHarmonicMoments

theorem unit_circle_second_moment_bound
    {ι : Type*} [Fintype ι] (p : ι → ℝ) (z : ι → ℂ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1)
    (hz : ∀ i, ‖z i‖ = 1) :
    ‖(∑ i, (p i : ℂ) * (z i)^2) - (∑ i, (p i : ℂ) * z i)^2‖ ≤
      1 - ‖(∑ i, (p i : ℂ) * z i)‖^2 := by
  let u := ∑ i, (p i : ℂ) * z i
  have hc : ∑ i, (p i : ℂ) = 1 := by exact_mod_cast hs
  have hre : ∑ i, p i * (z i).re = u.re := by
    simp [u, Complex.re_sum, Complex.mul_re]
  have him : ∑ i, p i * (z i).im = u.im := by
    simp [u, Complex.im_sum, Complex.mul_im]
  have hcenter :
      (∑ i, (p i : ℂ) * (z i - u)^2) =
        (∑ i, (p i : ℂ) * (z i)^2) - u^2 := by
    calc
      _ = ∑ i, ((p i : ℂ) * (z i)^2 - (p i : ℂ) * z i * (2*u) + (p i : ℂ) * u^2) := by
        apply Finset.sum_congr rfl
        intro i hi
        ring
      _ = _ := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul,
          ← Finset.sum_mul, hc, one_mul]
        change (∑ i, (p i : ℂ) * (z i)^2) - u * (2 * u) + u^2 = _
        ring
  have hvar : ∑ i, p i * ‖z i - u‖^2 = 1 - ‖u‖^2 := by
    calc
      _ = ∑ i, (p i + p i * ‖u‖^2 - (p i * (z i).re) * (2*u.re) -
                   (p i * (z i).im) * (2*u.im)) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [← Complex.normSq_eq_norm_sq, Complex.normSq_sub,
          Complex.normSq_eq_norm_sq, Complex.normSq_eq_norm_sq, hz i]
        simp only [Complex.mul_re, Complex.conj_re, Complex.conj_im]
        ring
      _ = _ := by
        simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.sum_mul, hs, hre,
          him, one_mul]
        conv_rhs => rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
        rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
        ring
  change ‖(∑ i, (p i : ℂ) * (z i)^2) - u^2‖ ≤ 1 - ‖u‖^2
  rw [← hcenter, ← hvar]
  refine (norm_sum_le _ _).trans_eq ?_
  apply Finset.sum_congr rfl
  intro i hi
  simp [norm_pow, Complex.norm_real, abs_of_nonneg (hp i)]

#print axioms unit_circle_second_moment_bound

end Bgs.BraggHarmonicMoments
