import Mathlib

theorem coherent_mask_half_lift (u x l N b : ℚ) (hN : N ≠ 0) :
    u*(x+l/2)/N-u*(x+(l+N*b)/2)/N= -u*b/2 := by
  field_simp [hN]
  ring

theorem coherent_mask_gaussian_complete_square (x r : ℝ) :
    x^2+(x+r)^2=2*(x+r/2)^2+r^2/2 := by ring

theorem coherent_mask_cauchy_pair (x y : ℝ) :
    2*x*y ≤ x^2+y^2 := by nlinarith [sq_nonneg (x-y)]

theorem coherent_mask_rank_one_norm (N x a : ℚ) (hN : N ≠ 0) :
    (1/N)*(x/N-a)= (x-N*a)/N^2 := by
  field_simp [hN]

theorem coherent_mask_dirichlet_scale (N D L : ℚ) (hN : N ≠ 0) :
    (1/N^2)*N*(1/N^3)*(D*N^3/L)=D/(N*L) := by
  by_cases hL : L=0
  · simp [hL]
  · field_simp [hN,hL]

theorem coherent_mask_fejer_weight (H j : ℝ) (hH : 0 ≤ H) (hj : |j| ≤ H) :
    (1:ℝ)/2 ≤ 1-|j|/(2*H+2) := by
  have hh : |j|/(2*H+2) ≤ 1/2 := by
    apply (div_le_iff₀ (by linarith : 0 < 2*H+2)).2
    linarith
  linarith

#print axioms coherent_mask_half_lift
#print axioms coherent_mask_gaussian_complete_square
#print axioms coherent_mask_cauchy_pair
#print axioms coherent_mask_rank_one_norm
#print axioms coherent_mask_dirichlet_scale
#print axioms coherent_mask_fejer_weight
