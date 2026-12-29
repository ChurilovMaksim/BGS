import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Complex.Basic

/-! Finite sparse affine normalization, one-endpoint graph, signed inclusion–
exclusion, and noncommutative activity algebra. No native gap or asymptotic
spectral statement is claimed by these finite declarations. -/
namespace Bgs.SparseGraphActivityConstituents
open scoped BigOperators Kronecker
open Matrix

section Probability
variable {X C : Type*} [Fintype X] [Fintype C] [DecidableEq C]

omit [DecidableEq C] in
/-- Exact probability of an arbitrary (not necessarily surjective) fibre,
using the supplied finite character expansion and arbitrary complex weights. -/
theorem weighted_fibre_probability {Y : Type*} [DecidableEq Y]
    (L : X → Y) (t : Y) (w : X → ℂ) (e : C → X → ℂ) (q : ℂ)
    (h : ∀ x, q * (∑ c, e c x) = if L x = t then 1 else 0) :
    (∑ x, if L x = t then w x else 0) =
      q * ∑ c, ∑ x, w x * e c x := by
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro x _
  rw [← mul_assoc, mul_comm q (w x), mul_assoc, h]
  split <;> simp_all

omit [DecidableEq C] in
/-- The background Fourier term one and nonnegative other terms
yield the exact probability lower bound, irrespective of surjectivity. -/
theorem background_probability (v : C → ℝ) (c₀ : C) (q p : ℝ)
    (hq : 0 ≤ q) (hv : ∀ c, 0 ≤ v c) (h₀ : v c₀ = 1)
    (h : p = q * ∑ c, v c) : q ≤ p := by
  have hs : 1 ≤ ∑ c, v c := by
    rw [← h₀]
    exact Finset.single_le_sum (fun c _ => hv c) (Finset.mem_univ c₀)
  rw [h]
  simpa using mul_le_mul_of_nonneg_left hs hq

omit [DecidableEq C] in
/-- Actual conditional scalar/matrix norm uses the true probability;
a uniformly bounded Fourier error with normalized coefficients pays 1/p. -/
theorem normalized_fourier_budget {V : Type*} [NormedAddCommGroup V] [NormedSpace ℂ V]
    (e : C → V) (w : C → ℂ) (B p : ℝ) (hp : 0 < p)
    (hB : 0 ≤ B) (he : ∀ i, ‖e i‖ ≤ B) (hw : ∑ i, ‖w i‖ ≤ 1) :
    ‖((p : ℂ)⁻¹) • (∑ i, w i • e i)‖ ≤ B/p := by
  rw [norm_smul, norm_inv, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hp, div_eq_mul_inv, mul_comm B]
  apply mul_le_mul_of_nonneg_left _ (inv_nonneg.mpr hp.le)
  calc
    ‖∑ i, w i • e i‖ ≤ ∑ i, ‖w i • e i‖ := norm_sum_le _ _
    _ = ∑ i, ‖w i‖ * ‖e i‖ := by simp only [norm_smul]
    _ ≤ ∑ i, ‖w i‖ * B := Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (he i) (norm_nonneg _))
    _ = (∑ i, ‖w i‖)*B := (Finset.sum_mul _ _ _).symm
    _ ≤ 1*B := mul_le_mul_of_nonneg_right hw hB
    _ = B := one_mul _

/-- Weighted dual distance attenuates nonzero charged coordinates, even
when the background phases are arbitrary. -/
theorem weighted_dual_product {I : Type*} [Fintype I] [DecidableEq I]
    (charged : I → Bool) (eps : I → ℝ) (v : I → ℂ)
    (_h₀ : ∀ i, 0 ≤ eps i) (_h₁ : ∀ i, eps i ≤ 1)
    (h : ∀ i, ‖v i‖ ≤ if charged i then 1-eps i else 1) :
    ‖∏ i, v i‖ ≤ Real.exp (-∑ i, if charged i then eps i else 0) := by
  rw [norm_prod, ← Finset.sum_neg_distrib, Real.exp_sum]
  apply Finset.prod_le_prod (fun i _ => norm_nonneg _)
  intro i _
  refine (h i).trans ?_
  cases charged i
  · simp
  · simp only [if_true]
    have hh := Real.add_one_le_exp (-eps i)
    linarith

/-- Scalar Fourier error: exactly one trivial character, all others
controlled by a common distance. -/
theorem relative_fourier_error (v : C → ℂ) (c₀ : C) (h₀ : v c₀ = 1) (B : ℝ)
    (h : ∀ c, c ≠ c₀ → ‖v c‖ ≤ B) :
    ‖(∑ c, v c)-1‖ ≤ ((Fintype.card C-1 : ℕ) : ℝ)*B := by
  classical
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ c₀), h₀, add_sub_cancel_right]
  calc
    ‖∑ c ∈ Finset.univ.erase c₀, v c‖ ≤ ∑ c ∈ Finset.univ.erase c₀, ‖v c‖ := norm_sum_le _ _
    _ ≤ ∑ _c ∈ Finset.univ.erase c₀, B := Finset.sum_le_sum (fun c hc => h c (Finset.ne_of_mem_erase hc))
    _ = _ := by simp

end Probability

section Graph
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Label placement in the full (before exterior coordinate restrictions)
one-endpoint graph assignment. -/
def endpointEmbed (χ : Equiv.Perm I) (x : I × (I × I)) :
    (I × I) × (I × I) := ((x.1,x.2.1),(χ x.1,x.2.2))

omit [Fintype I] [DecidableEq I] in
theorem endpointEmbed_injective (χ : Equiv.Perm I) : Function.Injective (endpointEmbed χ) := by
  intro x y h
  have h₁ := congrArg (fun t : (I × I) × (I × I) => t.1.1) h
  have h₂ := congrArg (fun t : (I × I) × (I × I) => t.1.2) h
  have h₃ := congrArg (fun t : (I × I) × (I × I) => t.2.2) h
  exact Prod.ext h₁ (Prod.ext h₂ h₃)

omit [Fintype I] [DecidableEq I] in
/-- Exact bare one-endpoint transfer entry factorization, keeping both
unrecorded legs, for arbitrary distinct calendar permutations. -/
theorem endpoint_graph_factorization (U V : Matrix I I ℂ) (χ ψ : Equiv.Perm I)
    (x y : I × (I × I)) :
    (((U ⊗ₖ V) ⊗ₖ (U ⊗ₖ V)).submatrix (endpointEmbed ψ) (endpointEmbed χ)) x y =
    ((fun i j => U i j * U (ψ i) (χ j) : Matrix I I ℂ) ⊗ₖ (V ⊗ₖ V)) x y := by
  change (U x.1 y.1 * V x.2.1 y.2.1) * (U (ψ x.1) (χ y.1) * V x.2.2 y.2.2) =
      (U x.1 y.1 * U (ψ x.1) (χ y.1)) * (V x.2.1 y.2.1 * V x.2.2 y.2.2)
  ring

omit [Fintype I] [DecidableEq I] in
/-- Narrowing either end by coordinate masks retains the exact factorization. -/
theorem endpoint_masked_factorization (U V : Matrix I I ℂ) (χ ψ : Equiv.Perm I)
    (e f : I × (I × I) → ℂ) (x y : I × (I × I)) :
    e x * (((U ⊗ₖ V) ⊗ₖ (U ⊗ₖ V)).submatrix (endpointEmbed ψ) (endpointEmbed χ)) x y * f y =
    e x * ((fun i j => U i j * U (ψ i) (χ j) : Matrix I I ℂ) ⊗ₖ (V ⊗ₖ V)) x y * f y := by
  rw [endpoint_graph_factorization]

omit [Fintype I] [DecidableEq I] in
/-- Permutation-relative relation really reparametrizes each date. -/
theorem relative_endpoint (χ ψ : Equiv.Perm I) (x : I) :
    (χ.symm.trans ψ) (χ x) = ψ x := by simp

omit [DecidableEq I] in
/-- Orthogonality of the other-leg recorder gives exact finite entry mass
factorization in every slice, without a count of free labels. -/
theorem free_leg_squared_mass (a : I → ℂ) (b : I → ℂ) :
    (∑ i, ∑ j, ‖a i*b j‖^2) =
    (∑ i, ‖a i‖^2)*(∑ j, ‖b j‖^2) := by
  simp_rw [norm_mul, mul_pow, ← Finset.mul_sum, ← Finset.sum_mul]

end Graph

section SignedIE
variable {I X R : Type*} [DecidableEq I] [CommRing R]

/-- Finite signed augmented inclusion-exclusion, on arbitrary events:
each event indicator is 0 or 1; the complement is exact at each record. -/
theorem event_complement_product (s : Finset I) (e : I → Bool) :
    (∏ i ∈ s, (1 - if e i then (1:R) else 0)) =
    if ∀ i ∈ s, e i = false then 1 else 0 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.prod_insert hi, ih]
    cases he : e i <;> simp [he]

/-- Exact arbitrary-weight inclusion-exclusion, with one term per subset
of complete-record events (zero or signed equality events alike). -/
theorem augmented_signed_ie [Fintype X] (s : Finset I) (e : I → X → Bool)
    (w : X → R) :
    (∑ x, if ∀ i ∈ s, e i x = false then w x else 0) =
      ∑ x, w x * (∑ t ∈ s.powerset, (-1 : R)^t.card *
        ∏ i ∈ t, if e i x then (1:R) else 0) := by
  classical
  apply Finset.sum_congr rfl
  intro x _
  have h := Finset.prod_sub (f := fun _ : I => (1:R)) (g := fun i => if e i x then 1 else 0) s
  simp only [Finset.prod_const_one, mul_one] at h
  rw [← h, event_complement_product]
  split <;> simp

omit [DecidableEq I] in
/-- Derangement offsets sum to zero in every additive group. -/
theorem permutation_offset_sum [Fintype I] {G : Type*} [AddCommGroup G]
    (π : Equiv.Perm I) (x : I → G) :
    ∑ i, (x (π i) - x i) = 0 := by
  rw [Finset.sum_sub_distrib, Equiv.sum_comp π x, sub_self]

/-- Equal-offset congruence coefficients. A derangement always leaves a
coefficient ±1, except the transposition where the coefficient is ±2. -/
def offsetCoeff (π : Equiv.Perm I) (i j k : I) : ℤ :=
    (if k = π i then 1 else 0) - (if k = i then 1 else 0) -
      (if k = π j then 1 else 0) + (if k = j then 1 else 0)

theorem offset_unit_coefficient (π : Equiv.Perm I) (i j : I)
    (hij : i ≠ j) (hi : π i ≠ i) (hj : π j ≠ j) :
    ∃ k, offsetCoeff π i j k = 1 ∨ offsetCoeff π i j k = -1 ∨
      offsetCoeff π i j k = 2 ∨ offsetCoeff π i j k = -2 := by
  refine ⟨i, ?_⟩
  by_cases h : i = π j <;> simp [offsetCoeff, Ne.symm hi, hij, h, hj, Ne.symm hj]

/-- Exact expansion of the equal-offset congruence into linear coefficients,
with arbitrary commutative-ring coordinate labels. -/
theorem offset_linear_form [Fintype I] {S : Type*} [CommRing S]
    (π : Equiv.Perm I) (i j : I) (x : I → S) :
    (∑ k, (offsetCoeff π i j k : S)*x k) =
      x (π i)-x i-x (π j)+x j := by
  classical
  simp only [offsetCoeff, Int.cast_add, Int.cast_sub, Int.cast_ite, Int.cast_one,
    Int.cast_zero, add_mul, sub_mul, Finset.sum_add_distrib, Finset.sum_sub_distrib]
  simp

/-- For a coefficient which is a unit, each fixed assignment of the other
coordinates determines precisely one missing coordinate. -/
theorem unit_affine_completion {S : Type*} [CommRing S] (u : Sˣ) (b t : S) :
    ∃! z : S, (u : S)*z+b=t := by
  refine ⟨↑u⁻¹ * (t-b), ?_, ?_⟩
  · change (u:S) * (↑u⁻¹ * (t-b)) + b = t
    rw [← mul_assoc, Units.mul_inv, one_mul, sub_add_cancel]
  · intro z hz
    have h : (u : S)*z = t-b := eq_sub_of_add_eq hz
    rw [← h, ← mul_assoc, Units.inv_mul, one_mul]

/-- The equal-offset linear form has a genuine invertible coefficient
over every odd composite modulus, with no field assumption. -/
theorem offset_unit_mod_odd (n : ℕ) (hn : Odd n) (π : Equiv.Perm I)
    (i j : I) (hij : i ≠ j) (hi : π i ≠ i) (hj : π j ≠ j) :
    ∃ k, IsUnit (offsetCoeff π i j k : ZMod n) := by
  obtain ⟨k,hk⟩ := offset_unit_coefficient π i j hij hi hj
  refine ⟨k, ?_⟩
  have hu : IsUnit (2 : ZMod n) := (ZMod.isUnit_iff_coprime 2 n).2 (Nat.coprime_two_left.2 hn)
  rcases hk with h|h|h|h
  · simp [h]
  · simp [h]
  · simpa [h] using hu
  · simpa [h] using hu.neg

end SignedIE

section Activity
variable {R : Type*} [Ring R]

/-- Each chronological date uses either inactive zero or active nonzero:
actual finite noncommutative expansion of the activity marker. -/
def activitySum (A B : R) : ℕ → R
  | 0 => 1
  | d+1 => A * activitySum A B d + B * activitySum A B d

theorem activity_power (A B : R) (d : ℕ) :
    activitySum A B d = (A+B)^d := by
  induction d with
  | zero => simp [activitySum]
  | succ d ih => rw [activitySum, ih, ← add_mul, pow_succ']

/-- Exact shifted chronological coefficient recursion. This retains
noncommuting words rather than using a commutative binomial theorem. -/
def activityCoeff (A B : R) : ℕ → ℕ → R
  | 0, a => if a=0 then 1 else 0
  | d+1, 0 => A * activityCoeff A B d 0
  | d+1, a+1 => A * activityCoeff A B d (a+1) + B * activityCoeff A B d a

theorem zero_activity_coeff (A B : R) (d : ℕ) :
    activityCoeff A B d 0 = A^d := by
  induction d with
  | zero => simp [activityCoeff]
  | succ d ih => rw [activityCoeff, ih, pow_succ']

theorem activity_coeff_above_degree (A B : R) (d a : ℕ) (h : d < a) :
    activityCoeff A B d a = 0 := by
  induction d generalizing a with
  | zero => simp [activityCoeff, Nat.ne_of_gt h]
  | succ d ih =>
    cases a with
    | zero => omega
    | succ a => rw [activityCoeff, ih _ (by omega), ih _ (by omega), mul_zero, mul_zero, add_zero]

/-- Removing the exactly zero record removes just the zero-word coefficient. -/
theorem active_nonzero_subtraction (A B : R) (d : ℕ) :
    activitySum A B d - activityCoeff A B d 0 = (A+B)^d-A^d := by
  rw [activity_power, zero_activity_coeff]

/-- Real attenuation loss for arbitrary complex phase and weighted exponent. -/
theorem active_complex_attenuation (z : ℂ) (h : ‖z‖ ≤ 1) (k : ℕ) (hk : 1 ≤ k) :
    ‖z^k‖ ≤ ‖z‖ := by
  rw [norm_pow]
  simpa using pow_le_pow_of_le_one (norm_nonneg _) h hk

/-- The chronological activity coefficients sum to the exact transfer
power. The two degree-shifted endpoint coefficients are handled explicitly. -/
theorem activity_coeff_sum (A B : R) (d : ℕ) :
    (∑ a ∈ Finset.range (d+1), activityCoeff A B d a) = (A+B)^d := by
  induction d with
  | zero => simp [activityCoeff]
  | succ d ih =>
    rw [Finset.sum_range_succ', activityCoeff]
    simp only [activityCoeff, Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [add_right_comm, ← mul_add, ← Finset.sum_range_succ', Finset.sum_range_succ,
      activity_coeff_above_degree A B d (d+1) (by omega), add_zero, ih,
      ← add_mul, pow_succ']

/-- Scalar activity variables can be extracted by exact active count even
when the transfer operators do not commute with one another. -/
theorem activity_coeff_scale {S : Type*} [CommSemiring S] [Algebra S R]
    (A B : R) (z : S) (d a : ℕ) :
    activityCoeff A (z • B) d a = z^a • activityCoeff A B d a := by
  induction d generalizing a with
  | zero =>
    by_cases ha : a=0
    · simp [activityCoeff, ha]
    · simp [activityCoeff, ha]
  | succ d ih =>
    cases a with
    | zero => simp [activityCoeff, ih]
    | succ a =>
      rw [activityCoeff, activityCoeff, ih, ih, Algebra.mul_smul_comm,
        Algebra.smul_mul_assoc, Algebra.mul_smul_comm, smul_smul, ← pow_succ', smul_add]

/-- Actual evaluation of the weighted noncommutative activity polynomial
with a central scalar variable. -/
theorem activity_polynomial_eval {S : Type*} [CommSemiring S] [Algebra S R]
    (A B : R) (z : S) (d : ℕ) :
    (∑ a ∈ Finset.range (d+1), z^a • activityCoeff A B d a) = (A+z • B)^d := by
  simp_rw [← activity_coeff_scale A B z]
  exact activity_coeff_sum A (z • B) d

end Activity
end Bgs.SparseGraphActivityConstituents

#print axioms Bgs.SparseGraphActivityConstituents.weighted_fibre_probability
#print axioms Bgs.SparseGraphActivityConstituents.background_probability
#print axioms Bgs.SparseGraphActivityConstituents.normalized_fourier_budget
#print axioms Bgs.SparseGraphActivityConstituents.weighted_dual_product
#print axioms Bgs.SparseGraphActivityConstituents.relative_fourier_error
#print axioms Bgs.SparseGraphActivityConstituents.endpointEmbed_injective
#print axioms Bgs.SparseGraphActivityConstituents.endpoint_graph_factorization
#print axioms Bgs.SparseGraphActivityConstituents.endpoint_masked_factorization
#print axioms Bgs.SparseGraphActivityConstituents.relative_endpoint
#print axioms Bgs.SparseGraphActivityConstituents.free_leg_squared_mass
#print axioms Bgs.SparseGraphActivityConstituents.event_complement_product
#print axioms Bgs.SparseGraphActivityConstituents.augmented_signed_ie
#print axioms Bgs.SparseGraphActivityConstituents.permutation_offset_sum
#print axioms Bgs.SparseGraphActivityConstituents.offset_unit_coefficient
#print axioms Bgs.SparseGraphActivityConstituents.offset_linear_form
#print axioms Bgs.SparseGraphActivityConstituents.unit_affine_completion
#print axioms Bgs.SparseGraphActivityConstituents.offset_unit_mod_odd
#print axioms Bgs.SparseGraphActivityConstituents.activity_power
#print axioms Bgs.SparseGraphActivityConstituents.zero_activity_coeff
#print axioms Bgs.SparseGraphActivityConstituents.activity_coeff_above_degree
#print axioms Bgs.SparseGraphActivityConstituents.active_nonzero_subtraction
#print axioms Bgs.SparseGraphActivityConstituents.active_complex_attenuation
#print axioms Bgs.SparseGraphActivityConstituents.activity_coeff_sum
#print axioms Bgs.SparseGraphActivityConstituents.activity_coeff_scale
#print axioms Bgs.SparseGraphActivityConstituents.activity_polynomial_eval
