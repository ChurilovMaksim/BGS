import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Data.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Finite Schur, signed-record, affine-fibre and minorization constituents.
The actual dynamical gaps, log-determinant localization and asymptotic
Gaussian/physical fixed-pin statements remain outside this module. -/
namespace Bgs.AffineSparseConstituents
open Matrix BigOperators
open scoped BigOperators

section Schur
variable {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
variable {K : Type*} [Field K]

/-- Exact determinant Jacobi relation with a supplied inverse Schur block. -/
theorem collision_jacobi (A : Matrix ι ι K) (B : Matrix ι κ K)
    (C : Matrix κ ι K) (D H : Matrix κ κ K) [Invertible A]
    (h : (D - C * ⅟A * B) * H = 1) :
    (Matrix.fromBlocks A B C D).det * H.det = A.det := by
  rw [Matrix.det_fromBlocks₁₁, mul_assoc, ← Matrix.det_mul, h, Matrix.det_one, mul_one]

/-- The collision block of a two-sided inverse is an inverse of the Schur
complement, derived from the actual block equations. -/
theorem collision_block_inverse (A : Matrix ι ι K) (B : Matrix ι κ K)
    (C : Matrix κ ι K) (D H : Matrix κ κ K) (Y : Matrix ι κ K)
    [Invertible A] (h₁ : A * Y + B * H = 0) (h₂ : C * Y + D * H = 1) :
    (D - C * ⅟A * B) * H = 1 := by
  have hY : Y = -(⅟A * B * H) := by
    have h := congrArg (fun X => ⅟A * X) h₁
    rw [Matrix.mul_add, ← Matrix.mul_assoc, invOf_mul_self, Matrix.one_mul, Matrix.mul_zero,
      ← Matrix.mul_assoc] at h
    exact eq_neg_of_add_eq_zero_left h
  rw [hY, Matrix.mul_neg, ← Matrix.mul_assoc, ← Matrix.mul_assoc] at h₂
  rw [Matrix.sub_mul, sub_eq_add_neg, add_comm]
  exact h₂

/-- Character-independent baselines cancel even before analytic coefficients. -/
theorem subtract_common_character_term {χ : Type*} [Fintype χ]
    (w f : χ → K) (b : K) (h : ∑ x, w x = 0) :
    (∑ x, w x * (f x - b)) = ∑ x, w x * f x := by
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, h, zero_mul, sub_zero]

end Schur

section Signs
variable {G : Type*} [AddCommGroup G]

def signed (e : Bool) (x : G) : G := if e then -x else x

/-- Boolean xor is the actual composition of signed record constraints. -/
theorem signed_compose (a b : Bool) (x : G) :
    signed a (signed b x) = signed (xor a b) x := by
  cases a <;> cases b <;> simp [signed]

/-- Product of signs along an arbitrary finite path. -/
theorem signed_path (es : List Bool) (x : G) :
    es.foldr signed x = signed (es.foldr xor false) x := by
  induction es with
  | nil => simp [signed]
  | cons a es ih => simp only [List.foldr_cons, ih, signed_compose]

/-- A negative closed signed constraint path forces self-opposition. -/
theorem negative_closed_path (es : List Bool) (x : G)
    (h : es.foldr xor false = true) (hc : es.foldr signed x = x) : x = -x := by
  rw [signed_path, h] at hc
  simpa [signed] using hc.symm

/-- Sign equivalence is transitive without choosing representatives. -/
theorem signed_equivalence_transitive (x y z : G)
    (hxy : ∃ a, y = signed a x) (hyz : ∃ b, z = signed b y) :
    ∃ c, z = signed c x := by
  obtain ⟨a, rfl⟩ := hxy
  obtain ⟨b, rfl⟩ := hyz
  exact ⟨xor b a, signed_compose b a x⟩
end Signs

section Fibre
variable {X Y : Type*} [Fintype X] [DecidableEq Y]

/-- For arbitrary complex observables, insertion of an exact finite
character indicator yields the unnormalized fibre sum. -/
theorem fibre_fourier_sum {χ : Type*} [Fintype χ]
    (L : X → Y) (c : Y → χ → ℂ) (F : X → ℂ) (t : Y) (n : ℂ)
    (h : ∀ y, (∑ j, c y j) = if y = t then n else 0) :
    (∑ j, ∑ x, c (L x) j * F x) =
    n * ∑ x, if L x = t then F x else 0 := by
  rw [Finset.sum_comm]
  rw [Finset.mul_sum]
  simp_rw [← Finset.sum_mul, h]
  apply Finset.sum_congr rfl
  intro i _
  split <;> simp_all

/-- A surjective finite-module map detects all dual coefficients; this uses
no field or prime modulus assumption. -/
theorem surjective_dual_detect {n d k : ℕ} [NeZero n]
    (L : (Fin d → ZMod n) → (Fin k → ZMod n))
    (hL : Function.Surjective L) (ξ : Fin k → ZMod n)
    (h : ∀ x, ∑ j, ξ j * L x j = 0) : ξ = 0 := by
  classical
  funext i
  obtain ⟨x, hx⟩ := hL (fun j => if j = i then 1 else 0)
  have he := h x
  rw [hx] at he
  simpa using he

/-- Translation between additive group fibres by a preimage of the
difference, including composite cyclic modulus. -/
def fibreTranslate {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    (L : A →+ B) (s t : B) (u : A) (hu : L u = t-s) :
    {x : A // L x = s} ≃ {x : A // L x = t} where
  toFun x := ⟨x.val+u, by simp [x.property, hu, add_sub_cancel]⟩
  invFun x := ⟨x.val-u, by simp [x.property, hu]⟩
  left_inv x := by ext; simp
  right_inv x := by ext; simp

theorem equal_fibre_card {A B : Type*} [AddCommGroup A] [AddCommGroup B]
    [Fintype A] [DecidableEq B] (L : A →+ B) (hL : Function.Surjective L) (s t : B) :
    Fintype.card {x : A // L x = s} = Fintype.card {x : A // L x = t} := by
  obtain ⟨u, hu⟩ := hL (t-s)
  exact Fintype.card_congr (fibreTranslate L s t u hu)

end Fibre

section Sparse
/-- Actual ring soft twirl decomposition if background agrees with projection. -/
theorem soft_twirl_identity {R : Type*} [Ring R] (C P : R) (h : C * P = P)
    (a : R) : P + a * (C * (1-P)) = a*C+(1-a)*P := by
  rw [mul_sub, mul_one, h, mul_sub, sub_mul, one_mul]
  abel

/-- Exact soft squared loss bound, without assuming equality of the
background complement norm. -/
theorem soft_squared_loss (e p d c : ℝ) (_he₀ : 0 ≤ e) (_he₁ : e ≤ 1)
    (hc : c ≤ d) :
    e*(2-e)*d ≤ (p+d)-(p+(1-e)^2*c) := by
  have h := mul_nonneg (sq_nonneg (1-e)) (sub_nonneg.mpr hc)
  nlinarith

/-- Recover the norm bound from the soft squared loss. -/
theorem soft_norm_gap (u x : ℝ) (_hu : 0 ≤ u) (hu' : u ≤ 1)
    (_hx : 0 ≤ x) (h : x^2 ≤ 1-u) : x ≤ 1-u/2 := by
  by_contra hn
  have hn' : 1-u/2 < x := lt_of_not_ge hn
  have hh : (1-u/2)^2 < x^2 := by
    apply sq_lt_sq' <;> linarith
  nlinarith [sq_nonneg u]

/-- A Bernoulli exponential moment is bounded by its exponential envelope. -/
theorem bernoulli_exp_budget (p : ℝ) (_hp : 0 ≤ p) (t : ℝ) :
    (1-p)+p*Real.exp t ≤ Real.exp (p*(Real.exp t-1)) := by
  have h := Real.add_one_le_exp (p*(Real.exp t-1))
  linarith

/-- Independent Bernoulli exponential moment envelope at arbitrary parameters. -/
theorem bernoulli_product_budget {I : Type*} [Fintype I]
    (p : I → ℝ) (h₀ : ∀ i, 0 ≤ p i) (h₁ : ∀ i, p i ≤ 1) (t : ℝ) :
    (∏ i : I, ((1-p i)+p i*Real.exp t)) ≤ Real.exp (∑ i, p i*(Real.exp t-1)) := by
  rw [Real.exp_sum]
  exact Finset.prod_le_prod (s := Finset.univ) (fun i _ => add_nonneg (by linarith [h₁ i])
    (mul_nonneg (h₀ i) (Real.exp_pos t).le)) (fun i _ => bernoulli_exp_budget (p i) (h₀ i) t)

/-- Conditioning deletes a tail and renormalizes. Actual bounded complex
numerator error from separate kept/removed mass bounds. -/
theorem conditioned_complex_error (a b : ℂ) (δ M : ℝ)
    (hδ₀ : 0 ≤ δ) (hδ : δ < 1) (hM : 0 ≤ M)
    (ha : ‖a‖ ≤ M*(1-δ)) (hb : ‖b‖ ≤ M*δ) :
    ‖a / ((1-δ : ℝ) : ℂ) - (a+b)‖ ≤ 2*M*δ/(1-δ) := by
  have hden : (0:ℝ) < 1-δ := by linarith
  have hcden : (((1-δ : ℝ) : ℂ)) ≠ 0 := by exact_mod_cast hden.ne'
  have he : a / ((1-δ : ℝ) : ℂ) - (a+b) =
      ((δ : ℂ)*a-((1-δ : ℝ) : ℂ)*b) / ((1-δ : ℝ) : ℂ) := by
    push_cast at *
    field_simp
    ring
  rw [he, norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hden]
  apply (div_le_div_iff_of_pos_right hden).2
  calc
    _ ≤ ‖(δ : ℂ)*a‖ + ‖((1-δ : ℝ):ℂ)*b‖ := norm_sub_le _ _
    _ = δ*‖a‖ + (1-δ)*‖b‖ := by rw [norm_mul, norm_mul, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg hδ₀, abs_of_pos hden]
    _ ≤ δ*(M*(1-δ)) + (1-δ)*(M*δ) := add_le_add (mul_le_mul_of_nonneg_left ha hδ₀) (mul_le_mul_of_nonneg_left hb hden.le)
    _ ≤ 2*M*δ := by nlinarith [mul_nonneg hM (sq_nonneg δ)]

end Sparse
end Bgs.AffineSparseConstituents

#print axioms Bgs.AffineSparseConstituents.collision_jacobi
#print axioms Bgs.AffineSparseConstituents.collision_block_inverse
#print axioms Bgs.AffineSparseConstituents.subtract_common_character_term
#print axioms Bgs.AffineSparseConstituents.signed_compose
#print axioms Bgs.AffineSparseConstituents.signed_path
#print axioms Bgs.AffineSparseConstituents.negative_closed_path
#print axioms Bgs.AffineSparseConstituents.signed_equivalence_transitive
#print axioms Bgs.AffineSparseConstituents.fibre_fourier_sum
#print axioms Bgs.AffineSparseConstituents.surjective_dual_detect
#print axioms Bgs.AffineSparseConstituents.equal_fibre_card
#print axioms Bgs.AffineSparseConstituents.soft_twirl_identity
#print axioms Bgs.AffineSparseConstituents.soft_squared_loss
#print axioms Bgs.AffineSparseConstituents.soft_norm_gap
#print axioms Bgs.AffineSparseConstituents.bernoulli_exp_budget
#print axioms Bgs.AffineSparseConstituents.bernoulli_product_budget
#print axioms Bgs.AffineSparseConstituents.conditioned_complex_error
