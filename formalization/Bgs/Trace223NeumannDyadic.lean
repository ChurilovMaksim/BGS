import Mathlib
open scoped BigOperators

/-! TRACE-223/225 generic normed-ring certificate lemmas.

This is the analytic algebra behind the historical/fresh rest certificate.
It treats the local GEMM rounding enclosure and existence of the block
inverse as explicit inputs. It does not certify BLAS, Arb, floating arrays,
the spectral contour or the native BGS limit. -/
set_option autoImplicit false
namespace Bgs.Trace223NeumannDyadic

variable {A : Type*} [NormedRing A]

/-- A certified addition-chain anchor propagates by submultiplicativity.
No normality, diagonalizability or commutative ring is required. -/
theorem power_add_bound (x : A) (i j : ℕ) (s t : ℝ)
    (hi : ‖x^i‖ ≤ s) (hj : ‖x^j‖ ≤ t) :
    ‖x^(i+j)‖ ≤ s*t := by
  rw [pow_add]
  exact (norm_mul_le _ _).trans
    (mul_le_mul hi hj (norm_nonneg _) ((norm_nonneg _).trans hi))

/-- Take a tighter bound only when both candidate anchor bounds are valid. -/
theorem power_min_bound (x : A) (i : ℕ) (s t : ℝ)
    (hs : ‖x^i‖ ≤ s) (ht : ‖x^i‖ ≤ t) :
    ‖x^i‖ ≤ min s t :=
  le_min hs ht

/-- Error propagation for a rounded unequal product.
The order of factors is essential in this noncommutative expansion.
The local enclosure hround is supplied by a separate floating-point proof. -/
theorem product_error (x y a b c : A) (ea eb sa sb r : ℝ)
    (ha : ‖x-a‖ ≤ ea) (hb : ‖y-b‖ ≤ eb)
    (hsa : ‖a‖ ≤ sa) (hsb : ‖b‖ ≤ sb)
    (hr : ‖a*b-c‖ ≤ r) :
    ‖x*y-c‖ ≤ sa*eb + ea*sb + ea*eb + r := by
  have ea0 : 0 ≤ ea := (norm_nonneg _).trans ha
  have eb0 : 0 ≤ eb := (norm_nonneg _).trans hb
  have sa0 : 0 ≤ sa := (norm_nonneg _).trans hsa
  have h1 : ‖a*(y-b)‖ ≤ sa*eb :=
    (norm_mul_le _ _).trans (mul_le_mul hsa hb (norm_nonneg _) sa0)
  have h2 : ‖(x-a)*b‖ ≤ ea*sb :=
    (norm_mul_le _ _).trans (mul_le_mul ha hsb (norm_nonneg _) ea0)
  have h3 : ‖(x-a)*(y-b)‖ ≤ ea*eb :=
    (norm_mul_le _ _).trans (mul_le_mul ha hb (norm_nonneg _) ea0)
  rw [show x*y-c = ((a*(y-b)+(x-a)*b)+(x-a)*(y-b))+(a*b-c) by
    noncomm_ring]
  calc
    _ ≤ ‖(a*(y-b)+(x-a)*b)+(x-a)*(y-b)‖ + ‖a*b-c‖ :=
      norm_add_le _ _
    _ ≤ (‖a*(y-b)+(x-a)*b‖ + ‖(x-a)*(y-b)‖) + ‖a*b-c‖ :=
      add_le_add (norm_add_le _ _) le_rfl
    _ ≤ (‖a*(y-b)‖+‖(x-a)*b‖+‖(x-a)*(y-b)‖)+‖a*b-c‖ :=
      add_le_add (add_le_add (norm_add_le _ _) le_rfl) le_rfl
    _ ≤ _ := add_le_add (add_le_add (add_le_add h1 h2) h3) hr

/-- Dyadic recurrence: E_{2k} ≤ 2 s_k E_k + E_k² + local roundoff. -/
theorem dyadic_error (x a c : A) (e s r : ℝ)
    (he : ‖x-a‖ ≤ e) (hs : ‖a‖ ≤ s) (hr : ‖a*a-c‖ ≤ r) :
    ‖x*x-c‖ ≤ 2*s*e + e^2 + r := by
  have h := product_error x x a a c e e s s r he he hs hs hr
  calc
    _ ≤ s*e+e*s+e*e+r := h
    _ = _ := by ring

/-- An approximate anchor with certified absolute error. -/
theorem anchor_bound (x a : A) (s e : ℝ)
    (hs : ‖a‖ ≤ s) (he : ‖x-a‖ ≤ e) : ‖x‖ ≤ s+e := by
  rw [show x = a+(x-a) by abel]
  exact (norm_add_le _ _).trans (add_le_add hs he)

/-- Finite geometric polynomial (in an arbitrary noncommutative ring). -/
def blockSum (x : A) (p : ℕ) : A := ∑ j ∈ Finset.range p, x^j

/-- Algebraic block identity; valid also at p=0. -/
theorem block_factor (x : A) (p : ℕ) :
    (1-x)*blockSum x p = 1-x^p := by
  induction p with
  | zero => simp [blockSum]
  | succ p ih =>
      have hstep : blockSum x (p+1) = blockSum x p + x^p := by
        simp only [blockSum, Finset.sum_range_succ]
      rw [hstep, mul_add, ih, pow_succ', sub_mul, one_mul]
      abel

/-- Finite norm envelope used for the numerator of the Neumann bound. -/
theorem block_sum_bound (x : A) (p : ℕ) (B : ℕ → ℝ)
    (hB : ∀ j < p, ‖x^j‖ ≤ B j) :
    ‖blockSum x p‖ ≤ ∑ j ∈ Finset.range p, B j := by
  unfold blockSum
  exact (norm_sum_le _ _).trans (Finset.sum_le_sum
    (fun j hj => hB j (Finset.mem_range.mp hj)))

/-- Norm estimate for a supplied right inverse of 1-y.
This lemma does not assert that such an inverse exists: in the application,
existence follows from the separate Banach-algebra Neumann theorem. -/
theorem inverse_bound (y u : A) (t : ℝ)
    (hone : ‖(1 : A)‖ ≤ 1) (ht : ‖y‖ ≤ t) (hsmall : t < 1)
    (hu : (1-y)*u = 1) :
    ‖u‖ ≤ 1/(1-t) := by
  have hfix : u = 1+y*u := by
    rw [sub_mul, one_mul] at hu
    calc
      u = (u-y*u)+y*u := by abel
      _ = _ := by rw [hu]
  have hb : ‖u‖ ≤ 1+t*‖u‖ := by
    calc
      ‖u‖ = ‖1+y*u‖ := congrArg (fun z : A => ‖z‖) hfix
      _ ≤ ‖(1:A)‖+‖y*u‖ := norm_add_le _ _
      _ ≤ 1+t*‖u‖ := add_le_add hone
        ((norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right ht (norm_nonneg _)))
  apply (le_div_iff₀ (sub_pos.mpr hsmall)).mpr
  calc
    ‖u‖*(1-t) = ‖u‖-t*‖u‖ := by ring
    _ ≤ 1 := by linarith

/-- A p-step block inverse is a right inverse of 1-x (no commutativity
assumption about u). Its norm uses the finite anchor sum. -/
theorem block_neumann (x u : A) (p : ℕ) (t : ℝ) (B : ℕ → ℝ)
    (hone : ‖(1 : A)‖ ≤ 1) (ht : ‖x^p‖ ≤ t) (hsmall : t < 1)
    (hB : ∀ j < p, ‖x^j‖ ≤ B j)
    (hu : (1-x^p)*u = 1) :
    (1-x)*(blockSum x p*u) = 1 ∧
      ‖blockSum x p*u‖ ≤ (∑ j ∈ Finset.range p, B j)/(1-t) := by
  constructor
  · rw [← mul_assoc, block_factor, hu]
  · have hS := block_sum_bound x p B hB
    have hI := inverse_bound (x^p) u t hone ht hsmall hu
    calc
      _ ≤ ‖blockSum x p‖*‖u‖ := norm_mul_le _ _
      _ ≤ (∑ j ∈ Finset.range p, B j)*(1/(1-t)) :=
        mul_le_mul hS hI (norm_nonneg _) ((norm_nonneg _).trans hS)
      _ = _ := by simp [div_eq_mul_inv]

/-- A supplied left inverse of 1-x agrees with the block right inverse.
Thus this estimate applies to the genuine two-sided resolvent. -/
theorem block_inverse_agrees (x u v : A) (p : ℕ)
    (hu : (1-x^p)*u = 1) (hv : v*(1-x) = 1) :
    v = blockSum x p*u := by
  have hr : (1-x)*(blockSum x p*u) = 1 := by
    rw [← mul_assoc, block_factor, hu]
  calc
    v = v*1 := by rw [mul_one]
    _ = v*((1-x)*(blockSum x p*u)) := by rw [hr]
    _ = (v*(1-x))*(blockSum x p*u) := by rw [mul_assoc]
    _ = _ := by rw [hv, one_mul]

/-- Norm of the three summands in a triangular block resolvent.
Here the blocks are understood as zero-extended operators in one ring,
and the embedding/isometry and the block formula are separate inputs. -/
theorem triangular_resolvent_bound (u x v : A) (U X V : ℝ)
    (hu : ‖u‖ ≤ U) (hx : ‖x‖ ≤ X) (hv : ‖v‖ ≤ V) :
    ‖u+u*x*v+v‖ ≤ U*(1+X*V)+V := by
  have hU : 0 ≤ U := (norm_nonneg _).trans hu
  have hX : 0 ≤ X := (norm_nonneg _).trans hx
  have hux : ‖u*x‖ ≤ U*X :=
    (norm_mul_le _ _).trans (mul_le_mul hu hx (norm_nonneg _) hU)
  have huv : ‖u*x*v‖ ≤ U*X*V :=
    (norm_mul_le _ _).trans
      (mul_le_mul hux hv (norm_nonneg _) (mul_nonneg hU hX))
  calc
    _ ≤ ‖u+u*x*v‖ + ‖v‖ := norm_add_le _ _
    _ ≤ ‖u‖ + ‖u*x*v‖ + ‖v‖ := add_le_add (norm_add_le _ _) le_rfl
    _ ≤ U+U*X*V+V := add_le_add (add_le_add hu huv) hv
    _ = _ := by ring

/-- Perturbative right-inverse norm correction. The input is the
right inverse of the perturbation factor 1-d*r; this avoids hiding
the analytic inverse-existence theorem inside scalar arithmetic. -/
theorem perturbation_resolvent_bound (d r u : A) (D R : ℝ)
    (hone : ‖(1 : A)‖ ≤ 1)
    (hd : ‖d‖ ≤ D) (hr : ‖r‖ ≤ R) (hsmall : D*R < 1)
    (hu : (1-d*r)*u = 1) :
    ‖r*u‖ ≤ R/(1-D*R) := by
  have hD : 0 ≤ D := (norm_nonneg _).trans hd
  have hR : 0 ≤ R := (norm_nonneg _).trans hr
  have hprod : ‖d*r‖ ≤ D*R :=
    (norm_mul_le _ _).trans (mul_le_mul hd hr (norm_nonneg _) hD)
  have hI := inverse_bound (d*r) u (D*R) hone hprod hsmall hu
  calc
    _ ≤ ‖r‖*‖u‖ := norm_mul_le _ _
    _ ≤ R*(1/(1-D*R)) := mul_le_mul hr hI (norm_nonneg _) hR
    _ = _ := by simp [div_eq_mul_inv]

#print axioms power_add_bound
#print axioms power_min_bound
#print axioms product_error
#print axioms dyadic_error
#print axioms anchor_bound
#print axioms block_factor
#print axioms block_sum_bound
#print axioms inverse_bound
#print axioms block_neumann
#print axioms block_inverse_agrees
#print axioms triangular_resolvent_bound
#print axioms perturbation_resolvent_bound
end Bgs.Trace223NeumannDyadic
