import Mathlib
open scoped BigOperators

/-!
Finite algebraic guards only: weighted push-forward and convolution,
nonzero scalar scale normalization, and checked rational exponent margins.
No claim of a formalized packet norm, infinite Fourier algebra, geometric
sewing, oscillatory estimate or spectral limit. Compilation pending.
-/
namespace Bgs.WeightedConvolutionGuard

/-- Finite many-to-one regrouping does not increase weighted absolute mass. -/
theorem weighted_pushforward_bound {ι κ : Type*} [Fintype κ]
    [DecidableEq κ] (s : Finset ι) (p : ι → κ) (a : ι → ℂ)
    (w : κ → ℝ) (hw : ∀ z, 0 ≤ w z) :
    (∑ z, w z * ‖∑ i ∈ s, if p i = z then a i else 0‖) ≤
      ∑ i ∈ s, w (p i) * ‖a i‖ := by
  classical
  calc
    (∑ z, w z * ‖∑ i ∈ s, if p i = z then a i else 0‖) ≤
        ∑ z, w z * (∑ i ∈ s, ‖if p i = z then a i else 0‖) := by
      apply Finset.sum_le_sum
      intro z _
      exact mul_le_mul_of_nonneg_left (norm_sum_le _ _) (hw z)
    _ = ∑ z, ∑ i ∈ s, if p i = z then w z * ‖a i‖ else 0 := by
      apply Finset.sum_congr rfl
      intro z _
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      by_cases h : p i = z <;> simp [h]
    _ = ∑ i ∈ s, w (p i) * ‖a i‖ := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      simp [Finset.sum_ite_eq]

/-- The finite additive convolution algebra bound, using the pair-index
form (every summand is assigned to its exact sum label). -/
theorem finite_weighted_convolution_bound {G : Type*} [Fintype G]
    [DecidableEq G] [Add G] (a b : G → ℂ) (w : G → ℝ)
    (hw : ∀ z, 0 ≤ w z) (hsub : ∀ x y, w (x + y) ≤ w x * w y) :
    (∑ z, w z * ‖∑ xy : G × G,
        if xy.1 + xy.2 = z then a xy.1 * b xy.2 else 0‖) ≤
      (∑ x, w x * ‖a x‖) * (∑ y, w y * ‖b y‖) := by
  classical
  calc
    (∑ z, w z * ‖∑ xy : G × G,
          if xy.1 + xy.2 = z then a xy.1 * b xy.2 else 0‖) ≤
        ∑ xy : G × G, w (xy.1 + xy.2) * ‖a xy.1 * b xy.2‖ :=
      weighted_pushforward_bound Finset.univ
        (fun xy : G × G => xy.1 + xy.2)
        (fun xy => a xy.1 * b xy.2) w hw
    _ ≤ ∑ xy : G × G, (w xy.1 * ‖a xy.1‖) * (w xy.2 * ‖b xy.2‖) := by
      apply Finset.sum_le_sum
      intro xy _
      rw [norm_mul]
      calc
        w (xy.1 + xy.2) * (‖a xy.1‖ * ‖b xy.2‖) ≤
            (w xy.1 * w xy.2) * (‖a xy.1‖ * ‖b xy.2‖) :=
          mul_le_mul_of_nonneg_right (hsub _ _) (mul_nonneg (norm_nonneg _) (norm_nonneg _))
        _ = (w xy.1 * ‖a xy.1‖) * (w xy.2 * ‖b xy.2‖) := by ring
    _ = (∑ x, w x * ‖a x‖) * (∑ y, w y * ‖b y‖) := by
      rw [Fintype.sum_prod_type, Finset.sum_mul_sum]

/-- Mesoscopic Jacobian versus all-variable oscillatory scale: exact
algebra with powers, no asymptotic or analytical bound hidden here. -/
theorem mesoscopic_scale_cancel (N a b : ℝ) (k : ℕ)
    (hN : N ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) :
    (a*b)^k / (N*(a*b))^k = 1 / N^k := by
  rw [mul_pow N (a * b) k]
  field_simp [pow_ne_zero _ hN, pow_ne_zero _ (mul_ne_zero ha hb)] <;> ring

/-- Conservative rational exponent margins used in the hard kernel proof. -/
theorem hard_kernel_rational_margins :
    (98/100 : ℚ)*(7/4)-1 = 715/1000 ∧
    (1-(98/100 : ℚ)*(1/4))/2 = 3775/10000 ∧
    (36/100 : ℚ)+(70/100) > 1+1/1000 ∧
    (2/100 : ℚ)/10 > 1/1000 ∧
    (70/100 : ℚ)/4-(30/100)/10 > 1/1000 := by
  norm_num

/-- Exact rational chart-distortion margins for mesoscopic sewing. -/
theorem mesoscopic_distortion_margins :
    ((98/100 : ℚ)/(102/100))*(98/100) > 94/100 ∧
    ((102/100 : ℚ)/(98/100))^2*(402/100)/5 < 872/1000 := by
  norm_num

/-- High-edge-rich cycles. These are exponent inequalities, not
operator-norm theorems. -/
theorem high_rich_exponent (l h : ℚ) (hh : l ≤ h) :
    (106/100)*l ≤ (36/100)*(2*l-h)+(70/100)*h := by
  linarith

theorem many_defect_exponent (l h j : ℚ)
    (hh : 0 ≤ h) (hm : l/10 ≤ h+j) :
    (1002/1000)*l ≤ l+(6/100)*h+(2/100)*j := by
  linarith

theorem few_defect_exponent (l h j : ℚ)
    (hj : 0 ≤ j) (hm : h+j < l/10) :
    (1145/1000)*l < l-(30/100)*h+(2/100)*j+(175/1000)*l := by
  linarith

end Bgs.WeightedConvolutionGuard

#print axioms Bgs.WeightedConvolutionGuard.weighted_pushforward_bound
#print axioms Bgs.WeightedConvolutionGuard.finite_weighted_convolution_bound
#print axioms Bgs.WeightedConvolutionGuard.mesoscopic_scale_cancel
#print axioms Bgs.WeightedConvolutionGuard.hard_kernel_rational_margins

#print axioms Bgs.WeightedConvolutionGuard.mesoscopic_distortion_margins
#print axioms Bgs.WeightedConvolutionGuard.high_rich_exponent
#print axioms Bgs.WeightedConvolutionGuard.many_defect_exponent
#print axioms Bgs.WeightedConvolutionGuard.few_defect_exponent
