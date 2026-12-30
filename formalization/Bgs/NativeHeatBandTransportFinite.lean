import Mathlib

open Finset

theorem herglotz_fraction_nonnegative (x y T : ℝ) (hx : 0 ≤ x) (hT : 0 < T) :
    0 ≤ (x^2 + y^2 + T*x) / ((x+T)^2+y^2) := by positivity

theorem herglotz_weak_quarter (x y T : ℝ) (hx : 0 ≤ x) (hT : 0 < T)
    (h : T^2 ≤ x^2+y^2) :
    (1:ℝ)/4 ≤ (x^2+y^2+T*x)/((x+T)^2+y^2) := by
  have hz : 0 < x+T := by linarith
  have hd : 0 < (x+T)^2+y^2 := by positivity
  apply (le_div_iff₀ hd).2
  nlinarith [mul_nonneg (le_of_lt hT) hx]

theorem radial_coordinate_split (x y : ℝ) :
    x^2 ≤ 2*y^2+2*(x-y)^2 := by nlinarith [sq_nonneg (x-2*y)]

theorem min_tail_balance (p k : ℝ) : p - max (p-k) 0 = min p k := by
  by_cases h : k ≤ p
  · rw [max_eq_left (sub_nonneg.mpr h), min_eq_right h]; ring
  · have hh : p ≤ k := le_of_not_ge h
    rw [max_eq_right (sub_nonpos.mpr hh), min_eq_left hh]; ring

theorem finite_min_balance {ι : Type*} (s : Finset ι) (p : ℝ) (k w : ι → ℝ)
    (h : ∑ i ∈ s, w i = 1) :
    p - ∑ i ∈ s, max (p-k i) 0 * w i = ∑ i ∈ s, min p (k i)*w i := by
  calc
    p - ∑ i ∈ s, max (p-k i) 0 * w i =
        p * (∑ i ∈ s, w i) - ∑ i ∈ s, max (p-k i) 0 * w i := by rw [h, mul_one]
    _ = ∑ i ∈ s, (p-max (p-k i) 0)*w i := by
      simp_rw [sub_mul, sum_sub_distrib, mul_sum]
    _ = _ := by simp_rw [min_tail_balance]

theorem weak_time_set_bound (M C d : ℝ) (hM : 0 < M) (hC : 0 ≤ C)
    (hd : 0 ≤ d) (h : M*d ≤ C*Real.sqrt d) : d ≤ (C/M)^2 := by
  by_cases hz : d=0
  · subst d; positivity
  · have hs : 0 < Real.sqrt d := Real.sqrt_pos.2 (lt_of_le_of_ne hd (Ne.symm hz))
    have he : Real.sqrt d ^ 2 = d := Real.sq_sqrt hd
    have hb : M*Real.sqrt d ≤ C := by
      apply (le_of_mul_le_mul_right ?_ hs)
      nlinarith [h]
    have hc : Real.sqrt d ≤ C/M := (le_div_iff₀ hM).2 (by simpa [mul_comm] using hb)
    have hq : 0 ≤ C/M := div_nonneg hC hM.le
    nlinarith [mul_nonneg (sub_nonneg.mpr hc) (add_nonneg hq hs.le)]

#print axioms herglotz_fraction_nonnegative
#print axioms herglotz_weak_quarter
#print axioms radial_coordinate_split
#print axioms min_tail_balance
#print axioms finite_min_balance
#print axioms weak_time_set_bound
