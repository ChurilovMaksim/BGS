import Mathlib

open Finset

theorem exact_line_products {ι : Type*} [Fintype ι] (a b h e : ι → ℂ)
    (H : ∀ i, e i*a i=b i*h i) :
    (∏ i, e i)*(∏ i, a i)=(∏ i, b i)*(∏ i, h i) := by
  rw [← prod_mul_distrib, ← prod_mul_distrib]
  apply prod_congr rfl
  intro i _
  exact H i

theorem mask_row_column_scaling {ι : Type*} [Fintype ι] (a b : ι → ℂ)
    (M : ι → ι → ℂ) (σ : Equiv.Perm ι) :
    (∏ i, M i (σ i)*(b (σ i)/a i)) =
      (∏ i, M i (σ i))*((∏ i, b i)/(∏ i, a i)) := by
  rw [prod_mul_distrib, prod_div_distrib, Equiv.prod_comp σ b]

theorem exact_signed_path_telescope (f : ℕ → ℂ) (n : ℕ) (s : ℂ) :
    ∑ i ∈ range n, s*(f (i+1)-f i) = s*(f n-f 0) := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, ih]; ring

theorem block_slip_sum (m : ℕ) (u d : ℕ → ZMod m)
    (h : ∀ i, u (i+1)=u i+1+d i) (n : ℕ) :
    u n=u 0+(n:ZMod m)+ ∑ i ∈ range n, d i := by
  induction n with
  | zero => simp
  | succ n ih => rw [h n, ih, sum_range_succ, Nat.cast_succ]; ring

theorem short_slip_count_scalar (h big budget R : ℝ) (hR : 0<R)
    (htotal : R*big≤budget) (hbudget : budget≤R*h/2) : h/2≤h-big := by
  have hb : R*big≤R*(h/2) := by linarith
  have hb' : big≤h/2 := by
    apply le_of_mul_le_mul_left hb hR
  linarith

theorem chernoff_weight_pointwise (w t f L : ℝ) (hw : 0≤w) (ht : 0≤t)
    (h : L≤f) : w≤Real.exp (-t*L)*(w*Real.exp (t*f)) := by
  have he : 1≤Real.exp (t*(f-L)) := by
    rw [← Real.exp_zero]
    exact Real.exp_le_exp.mpr (mul_nonneg ht (sub_nonneg.mpr h))
  calc
    w = w*1 := by ring
    _ ≤ w*Real.exp (t*(f-L)) := mul_le_mul_of_nonneg_left he hw
    _ = _ := by
      rw [show t*(f-L)= -t*L+t*f by ring, Real.exp_add]
      ring

theorem paired_half_weight (A B eps : ℝ) (h : B-A≤eps) :
    Real.exp (-A/2-B/2)≤Real.exp (-B+eps/2) := by
  apply Real.exp_le_exp.mpr
  linarith

#print axioms exact_line_products
#print axioms mask_row_column_scaling
#print axioms exact_signed_path_telescope
#print axioms block_slip_sum
#print axioms short_slip_count_scalar
#print axioms chernoff_weight_pointwise
#print axioms paired_half_weight
