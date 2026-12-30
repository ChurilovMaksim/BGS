import Mathlib

open Finset

theorem coth_scalar_bound (t : ℝ) (ht : 0 < t) :
    1+2/(Real.exp (2*t)-1) ≤ 1+1/t := by
  have h : 2*t ≤ Real.exp (2*t)-1 := by linarith [Real.add_one_le_exp (2*t)]
  have hd : 0 < Real.exp (2*t)-1 := by linarith
  have hc : (2:ℝ)/(Real.exp (2*t)-1) ≤ 1/t := by
    apply (div_le_div_iff₀ hd ht).2
    linarith
  linarith

theorem subordination_x_bound (x k N : ℝ) (hx : 0 < x) (hk : 0 < k) (hN : 0 < N)
    (h : x ≤ 1+2*N/(k*x)) : x ≤ 1+Real.sqrt (2*N/k) := by
  have hpos : 0 ≤ 2*N/k := by positivity
  have hs : Real.sqrt (2*N/k)^2=2*N/k := Real.sq_sqrt hpos
  have hmul : x*(x-1)≤2*N/k := by
    have hh : x-1 ≤ 2*N/(k*x) := by linarith
    apply (le_div_iff₀ hk).2
    have ha := (le_div_iff₀ (mul_pos hk hx)).1 hh
    nlinarith [ha]
  by_contra! hbad
  have hgt : 0 < x-1-Real.sqrt (2*N/k) := by linarith
  have hg := mul_pos hgt hx
  have hn := mul_nonneg (Real.sqrt_nonneg (2*N/k)) (by linarith : 0 ≤ x-Real.sqrt (2*N/k))
  nlinarith [hg,hn,hs,hmul]

theorem exp_area_deficit (k N : ℝ) (_hk : 0 ≤ k) (_hN : 0 < N) :
    1-Real.exp (-2*k/N) ≤ 2*k/N := by
  have h : 1-2*k/N ≤ Real.exp (-2*k/N) := by
    calc
      1-2*k/N = (-2*k/N)+1 := by ring
      _ ≤ Real.exp (-2*k/N) := Real.add_one_le_exp _
  linarith only [h]

theorem area_band_weighted {ι : Type*} (s : Finset ι) (p b : ι → ℝ) (N u C : ℝ)
    (hN : 0 < N) (hu : 0≤u) (hp : ∀ i∈s, 0<p i) (hpu : ∀ i∈s, p i≤u*N)
    (hC : ∑ i ∈ s, b i^2/p i≤C/N) : ∑ i ∈ s, b i^2 ≤ u*C := by
  calc
    ∑ i ∈ s, b i^2 ≤ ∑ i ∈ s, u*N*(b i^2/p i) := by
      apply sum_le_sum
      intro i hi
      calc
        b i^2 = p i*(b i^2/p i) := by field_simp [ne_of_gt (hp i hi)]
        _ ≤ u*N*(b i^2/p i) := mul_le_mul_of_nonneg_right (hpu i hi) (div_nonneg (sq_nonneg _) (le_of_lt (hp i hi)))
    _ = u*N*(∑ i ∈ s, b i^2/p i) := by rw [mul_sum]
    _ ≤ u*N*(C/N) := mul_le_mul_of_nonneg_left hC (mul_nonneg hu (le_of_lt hN))
    _ = u*C := by field_simp

theorem sinh_log_factor (a m N : ℝ) (ha : a≠0) (hm : m≠0) (hN : N≠0) :
    a*(2/N)*(Real.sinh (a*m/N)/(a*m/N)) =
      (Real.exp (a*m/N)-Real.exp (-(a*m/N)))/m := by
  rw [Real.sinh_eq]
  field_simp

theorem lagrange_factor (p q : ℝ) (hp : p≠0) : p*(p*q/(p*p))=q := by field_simp

#print axioms coth_scalar_bound
#print axioms subordination_x_bound
#print axioms exp_area_deficit
#print axioms area_band_weighted
#print axioms sinh_log_factor
#print axioms lagrange_factor
