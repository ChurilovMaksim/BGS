import Mathlib
set_option autoImplicit false
open Finset
open scoped BigOperators

/-! Exact finite scalar/eigenbasis algebra from TRACE111 (4), (7), (8).
The derivative formulas, Poisson summation, native metaplectic covariance,
Pell multiplicities and asymptotic curvature are not asserted. -/
namespace Bgs.Trace111WeightedCurvature

variable {ι : Type*} [Fintype ι]

/-- Fully expanded weighted real pair contrast, no sign assumption.
With x=1 this is twice the unnormalized finite block variance. -/
theorem real_pair_contrast (q x : ι → ℝ) :
    (∑ i, ∑ j, (q i - q j)^2 * x i * x j) =
      2 * (∑ i, q i^2 * x i) * (∑ i, x i) -
      2 * (∑ i, q i * x i)^2 := by
  have hpt : ∀ i j,
      (q i-q j)^2*x i*x j =
        (q i^2*x i)*x j + x i*(q j^2*x j) -
          2*((q i*x i)*(q j*x j)) := by
    intro i j
    ring
  calc
    _ = ∑ i, ∑ j, ((q i^2*x i)*x j + x i*(q j^2*x j) -
          2*((q i*x i)*(q j*x j))) := by
      apply Finset.sum_congr rfl
      intro i hi
      exact Finset.sum_congr rfl fun j _ => hpt i j
    _ = ((∑ i, ∑ j, (q i^2*x i)*x j) + (∑ i, ∑ j, x i*(q j^2*x j))) -
          2*(∑ i, ∑ j, (q i*x i)*(q j*x j)) := by
      simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    _ = _ := by
      rw [← Finset.sum_mul_sum, ← Finset.sum_mul_sum, ← Finset.sum_mul_sum]
      ring

/-- Block variance identity and nonnegativity; valid with repeated
eigenvalues and arbitrary finite sets of real block eigenvalues. -/
theorem block_variance_nonneg (q : ι → ℝ) :
    0 ≤ (Fintype.card ι : ℝ) * (∑ i, q i^2) - (∑ i, q i)^2 := by
  have h := real_pair_contrast q (fun _ => (1 : ℝ))
  simp only [mul_one, Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at h
  have hn : 0 ≤ ∑ i, ∑ j, (q i-q j)^2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
  nlinarith only [h, hn]

noncomputable def weightedAmplitude (q : ι → ℝ) (z : ι → ℂ) : ℂ :=
  ∑ i, (q i : ℂ) * z i

/-- Exact one-time diagonal Hessian contrast in (7) after supplying
the derivative input. z may be arbitrary complex numbers; in TRACE111
z_i=lambda_i^m. No distinct-eigenvalue assumption. -/
theorem complex_pair_curvature (q : ι → ℝ) (z : ι → ℂ) :
    2 * ‖weightedAmplitude q z‖^2 -
      2 * (weightedAmplitude (fun i => q i^2) z * star (∑ i, z i)).re =
      -(∑ i, ∑ j, (q i-q j)^2 * (z i * star (z j)).re) := by
  have hRe (a : ι → ℝ) : (weightedAmplitude a z).re = ∑ i, a i*(z i).re := by
    simp [weightedAmplitude, Complex.re_sum, Complex.mul_re]
  have hIm (a : ι → ℝ) : (weightedAmplitude a z).im = ∑ i, a i*(z i).im := by
    simp [weightedAmplitude, Complex.im_sum, Complex.mul_im]
  have hpair : (∑ i, ∑ j, (q i-q j)^2 * (z i * star (z j)).re) =
      (∑ i, ∑ j, (q i-q j)^2*(z i).re*(z j).re) +
      (∑ i, ∑ j, (q i-q j)^2*(z i).im*(z j).im) := by
    have hpt : ∀ i j, (q i-q j)^2*(z i*star (z j)).re =
        (q i-q j)^2*(z i).re*(z j).re +
        (q i-q j)^2*(z i).im*(z j).im := by
      intro i j
      rw [Complex.star_def, Complex.mul_re, Complex.conj_re, Complex.conj_im]
      ring
    simp only [hpt, Finset.sum_add_distrib]
  rw [hpair, real_pair_contrast, real_pair_contrast, ← Complex.normSq_eq_norm_sq,
    Complex.normSq_apply, Complex.star_def, Complex.mul_re, Complex.conj_re,
    Complex.conj_im]
  simp only [hRe, hIm, Complex.re_sum, Complex.im_sum]
  ring

/-- Off-diagonal acceleration sign in (7); the term is not discarded. -/
theorem acceleration_re_im (β : ℝ) (z p : ℂ) :
    (Complex.I * (β : ℂ) * z * star p).re = -β * (z * star p).im := by
  simp only [Complex.star_def, Complex.mul_re, Complex.mul_im,
    Complex.I_re, Complex.I_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.conj_re, Complex.conj_im]
  ring

/-- Exact bilinear gradient identity behind (4), for the unweighted
complex diagonal entries at two arbitrary times, all cross terms retained. -/
theorem gradient_cross (a b : ℂ) :
    2 * a.im * b.im = (a * star b - a*b).re := by
  simp only [Complex.sub_re, Complex.star_def, Complex.mul_re,
    Complex.conj_re, Complex.conj_im]
  ring

/-- Weighted finite gradient energy expansion, retaining both signed
pieces and every pair of times. No absolute value inside the sum. -/
theorem weighted_gradient_cross {κ : Type*} [Fintype κ]
    (w : κ → ℝ) (a : κ → ℂ) :
    2*(∑ m, w m*(a m).im)^2 =
      ∑ m, ∑ n, w m*w n*(a m*star (a n)-a m*a n).re := by
  have hpt : ∀ m n, w m*w n*(a m*star (a n)-a m*a n).re =
      2*((w m*(a m).im)*(w n*(a n).im)) := by
    intro m n
    rw [← gradient_cross]
    ring
  rw [pow_two, Finset.sum_mul_sum]
  simp only [hpt, Finset.mul_sum]

#print axioms real_pair_contrast
#print axioms block_variance_nonneg
#print axioms complex_pair_curvature
#print axioms acceleration_re_im
#print axioms gradient_cross
#print axioms weighted_gradient_cross
end Bgs.Trace111WeightedCurvature
