import Mathlib
/-! Narrow finite guards only, not the analytic DLR uniqueness or native Abel bound. -/
namespace Bgs.RobustAbelDlrPhaseFinite
open scoped BigOperators
theorem radial_tangent_cancellation {ι : Type*} (s : Finset ι)
    (x f : ι → ℝ) (l c d : ℝ) (h : ∑ i ∈ s, (x i-l) = 0) :
    (∑ i ∈ s, (f i-c-d*(x i-l))) = ∑ i ∈ s, (f i-c) := by
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, h, mul_zero, sub_zero]
theorem positive_radial_difference (r c : ℝ) (hr : 0 ≤ r) (hc : c ≤ 1) :
    0 ≤ (1-r)^2+2*r*(1-c) :=
  add_nonneg (sq_nonneg _) (mul_nonneg (by positivity) (sub_nonneg.mpr hc))
theorem falling_factorial_two (n : ℕ) (hn : 2 ≤ n) :
    n*(n-1) = 2*(n.choose 2) := by
  rw [Nat.choose_two_right]
  have h : 2 ∣ n*(n-1) := by
    obtain (h | h) := Nat.even_or_odd n
    · exact dvd_mul_of_dvd_left h.two_dvd _
    · have h' : Even (n-1) := by
        obtain ⟨k,hk⟩ := h
        use k
        omega
      exact dvd_mul_of_dvd_right h'.two_dvd _
  exact (Nat.mul_div_cancel' h).symm
theorem bounded_covariance_guard (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a*b := mul_nonneg ha hb
theorem positive_rank_excess (k a w : ℝ) (hw : 0 ≤ w) :
    0 ≤ w*max (k-a) 0 := mul_nonneg hw (le_max_right _ _)
#print axioms radial_tangent_cancellation
#print axioms positive_radial_difference
#print axioms falling_factorial_two
#print axioms bounded_covariance_guard
#print axioms positive_rank_excess
end Bgs.RobustAbelDlrPhaseFinite
