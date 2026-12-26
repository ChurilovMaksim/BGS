import Mathlib

/-!
Finite numerical and nearest-alias guards for the translated four-root
contour deletion. The holomorphic branch, deck, Poisson and amplitude
arguments are not formalized here. Uncompiled draft.
-/

namespace Bgs

theorem far_strip_first_coordinate :
    (501/1000 : ℚ)*(355/100)+(708/1000)*(1/100) < 1813/1000 := by
  norm_num

theorem far_strip_second_coordinate :
    (708/1000 : ℚ)*(255/100)+(501/1000)*(1/100) < 1813/1000 := by
  norm_num

/-- Using pi < 22/7 and log 10 > 23/10, the Fourier factor on
    imaginary base coordinates ≤ 1.9 is less than 10^52.
    Only the rational comparison is proved here. -/
theorem far_fourier_strip_margin :
    (20 : ℚ)*(22/7)*(19/10) < 52*(23/10) := by
  norm_num

theorem far_vertical_field_scale :
    (1/10^80 : ℚ)*10^19*10^52 = 1/10^9 := by
  norm_num

theorem far_absolute_four_mass_exponent :
    (2 : ℚ)*(7/4)*(9/5) = 63/10 := by
  norm_num

theorem far_isotropic_contour_margin :
    (2 : ℚ)*(157/50)*(5/2)*(9/20) > 63/10+3/4 := by
  norm_num

theorem far_anisotropic_contour_margin :
    (2 : ℚ)*(157/50)*(21/20) > 63/10+29/100 := by
  norm_num

theorem far_small_amplitude_phase_margin :
    (40/10^9 : ℚ)*(7/4) + 100/10^18 < 1/100 := by
  norm_num

/-- A centered real number is no farther from zero than from any
    other integer, including either centered-representative tie. -/
theorem far_centered_nearest_alias (d : ℝ) (n : ℤ)
    (hd : |d| ≤ 1/2) :
    |d| ≤ |d+(n : ℝ)| := by
  rcases le_or_gt n 0 with hn | hn
  · rcases eq_or_lt_of_le hn with he | hl
    · simp [he]
    · have hni : n ≤ -1 := by omega
      have hnr : (n : ℝ) ≤ -1 := by exact_mod_cast hni
      have hh := (abs_le.mp hd).2
      have hsum : d+(n : ℝ) ≤ 0 := by linarith
      rw [abs_of_nonpos hsum]
      linarith
  · have hni : 1 ≤ n := by omega
    have hnr : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hni
    have hh := (abs_le.mp hd).1
    have hsum : 0 ≤ d+(n : ℝ) := by linarith
    rw [abs_of_nonneg hsum]
    linarith

theorem far_anisotropic_nearest_alias (d1 d2 : ℝ) (n1 n2 : ℤ)
    (h1 : |d1| ≤ 1/2) (h2 : |d2| ≤ 1/2) :
    max ((7/2)*|d2|) ((5/2)*|d1|) ≤
      max ((7/2)*|d2+(n1 : ℝ)|) ((5/2)*|d1+(n2 : ℝ)|) := by
  exact max_le_max
    (mul_le_mul_of_nonneg_left (far_centered_nearest_alias d2 n1 h2) (by norm_num))
    (mul_le_mul_of_nonneg_left (far_centered_nearest_alias d1 n2 h1) (by norm_num))

theorem far_anisotropic_threshold (d1 d2 : ℝ)
    (h : 42/100 ≤ |d1| ∨ 30/100 ≤ |d2|) :
    21/20 ≤ max ((7/2)*|d2|) ((5/2)*|d1|) := by
  rcases h with h | h
  · have hh : (21/20 : ℝ) ≤ (5/2)*|d1| := by linarith
    exact le_trans hh (le_max_right _ _)
  · have hh : (21/20 : ℝ) ≤ (7/2)*|d2| := by linarith
    exact le_trans hh (le_max_left _ _)

#print axioms far_strip_first_coordinate
#print axioms far_strip_second_coordinate
#print axioms far_fourier_strip_margin
#print axioms far_vertical_field_scale
#print axioms far_absolute_four_mass_exponent
#print axioms far_isotropic_contour_margin
#print axioms far_anisotropic_contour_margin
#print axioms far_small_amplitude_phase_margin
#print axioms far_centered_nearest_alias
#print axioms far_anisotropic_nearest_alias
#print axioms far_anisotropic_threshold

end Bgs

