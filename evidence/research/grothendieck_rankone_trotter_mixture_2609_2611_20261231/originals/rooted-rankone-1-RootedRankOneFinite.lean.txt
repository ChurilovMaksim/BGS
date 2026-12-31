import Mathlib

/-! Finite algebra only. No point-process, asymptotic or native result is formalized. -/
namespace RootedRankOneFinite

 theorem compensated_kernel (x r : ℝ) (hx : x ≠ 0) (hr : 0 < r) :
    1 / x - x / (r ^ 2 + x ^ 2) = r ^ 2 / (x * (r ^ 2 + x ^ 2)) := by
  have hd : r ^ 2 + x ^ 2 ≠ 0 := by positivity
  field_simp
  ring

 theorem pole_difference (u v x : ℝ) (hu : u ≠ x) (hv : v ≠ x) :
    1 / (u - x) - 1 / (v - x) = (v - u) / ((u - x) * (v - x)) := by
  have hu' : u - x ≠ 0 := sub_ne_zero.mpr hu
  have hv' : v - x ≠ 0 := sub_ne_zero.mpr hv
  field_simp
  ring

 theorem within_gap_positive (u v x e : ℝ) (he : 0 < e) (huv : u < v)
    (hx : x < u ∨ v < x) :
    0 < e * (v - u) / ((u - x) * (v - x)) := by
  have hp : 0 < (u - x) * (v - x) := by
    rcases hx with h | h
    · exact mul_pos (sub_pos.mpr h) (sub_pos.mpr (lt_trans h huv))
    · exact mul_pos_of_neg_of_neg (sub_neg.mpr (lt_trans huv h)) (sub_neg.mpr h)
  exact div_pos (mul_pos he (sub_pos.mpr huv)) hp

 theorem dirichlet_covariance_bound (n s t : ℝ) (hn : 0 < n) (hs : 0 ≤ s) (ht : 0 ≤ t) :
    (n * s - t) / (n + 1) ≤ s := by
  apply (div_le_iff₀ (by linarith : 0 < n + 1)).mpr
  nlinarith

 theorem profile_normalization (a : ℝ) :
    (1-a)/3 + 1/3 + (1+a)/3 = (1:ℝ) ∧
    (1-a)/3 + 1/6 + (1+a)/3 + 1/6 = (1:ℝ) := by
  constructor <;> ring

 theorem jump_rates_distinct (a r π : ℝ) (ha : 0 < a) (hr : 0 < r) (hp : 0 < π) :
    π * r / a = 2 * (π * r / (2*a)) ∧ π * r / (2*a) < π * r / a := by
  have ha0 : a ≠ 0 := ne_of_gt ha
  constructor
  · field_simp
  · apply (div_lt_div_iff₀ (by positivity : 0 < 2*a) ha).2
    have h : 0 < π * r * a := by positivity
    nlinarith

#print axioms compensated_kernel
#print axioms pole_difference
#print axioms within_gap_positive
#print axioms dirichlet_covariance_bound
#print axioms profile_normalization
#print axioms jump_rates_distinct
end RootedRankOneFinite
