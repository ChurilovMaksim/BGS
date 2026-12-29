import Mathlib.Analysis.MeanInequalities
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

open scoped BigOperators
namespace Bgs.DecoderPartitionConstituents
variable {I J K : Type*} [Fintype I] [Fintype J] [Fintype K]

-- Actual complex weighted fibre decoder, with selected point retained.
omit [Fintype I] in
theorem fibre_error [DecidableEq I] (s : Finset I) (d : I) (hd : d ∈ s) (f : I → ℂ) :
    ‖(∑ i ∈ s, f i) - f d‖ ≤ ∑ i ∈ s.erase d, ‖f i‖ := by
  classical
  rw [← Finset.sum_erase_add _ _ hd, add_sub_cancel_right]
  exact norm_sum_le _ _

omit [Fintype I] in
theorem fibre_mass_lower [DecidableEq I] (s : Finset I) (d : I) (hd : d ∈ s) (f : I → ℂ) :
    ‖f d‖ - (∑ i ∈ s.erase d, ‖f i‖) ≤ ‖∑ i ∈ s, f i‖ := by
  have h := fibre_error s d hd f
  have t := norm_sub_norm_le (f d) (∑ i ∈ s, f i)
  rw [norm_sub_rev] at t
  linarith

omit [Fintype I] in
theorem fibre_mass_upper (s : Finset I) (f : I → ℂ) :
    ‖∑ i ∈ s, f i‖ ≤ ∑ i ∈ s, ‖f i‖ := norm_sum_le _ _

-- Selected mass versus total mass and directed collision error.
theorem decoded_total_mass (total lost err observed : ℝ)
    (_hl : 0 ≤ lost) (he : 2*lost ≤ err) (ho : total - 2*lost ≤ observed) :
    total - err ≤ observed := by linarith

omit [Fintype I] in
theorem reciprocal_weight_identity (s : Finset I) (w : I → ℝ)
    (h : ∀ i ∈ s, 0 < w i) :
    (∑ i ∈ s, w i^2 * (w i)⁻¹) = ∑ i ∈ s, w i := by
  apply Finset.sum_congr rfl
  intro i hi
  have hn : w i ≠ 0 := ne_of_gt (h i hi)
  field_simp

omit [Fintype I] in
theorem restricted_wiener_error (s : Finset I) (r g d : I → ℝ)
    (B : ℝ) (hr : ∀ i ∈ s, 0 ≤ r i) (hd : ∀ i ∈ s, |d i| ≤ B) :
    (∑ i ∈ s, r i*g i) - B*(∑ i ∈ s, r i) ≤
      ∑ i ∈ s, r i*|g i-d i| := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro i hi
  have hdi := (le_abs_self (d i)).trans (hd i hi)
  have hg := le_abs_self (g i-d i)
  calc
    r i * g i - B * r i = r i * (g i - B) := by ring
    _ ≤ r i * |g i-d i| := mul_le_mul_of_nonneg_left (by linarith) (hr i hi)

-- Actual finite Schur diagonal energy, no diagonalizability assumption.
theorem diagonal_square_budget (a : I → I → ℂ) :
    ∑ i, ‖a i i‖^2 ≤ ∑ i, ∑ j, ‖a i j‖^2 := by
  classical
  apply Finset.sum_le_sum
  intro i _
  exact Finset.single_le_sum (fun j _ => sq_nonneg ‖a i j‖) (Finset.mem_univ i)

theorem threshold_rank (s : Finset I) (a : I → ℝ) (h : ℝ)
    (hn : ∀ i, 0 ≤ a i) (ht : ∀ i ∈ s, h ≤ a i) :
    (s.card : ℝ)*h ≤ ∑ i, a i := by
  classical
  calc
    _ = ∑ _i ∈ s, h := by simp
    _ ≤ ∑ i ∈ s, a i := Finset.sum_le_sum ht
    _ ≤ ∑ i, a i := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _ => hn i)

theorem fourth_loss (x ε : ℝ) (hx : 0 ≤ x) (h1 : x ≤ 1)
    (hε : 1-ε ≤ x) : 1-x^4 ≤ 4*ε := by
  have h2 : x*x ≤ x := by nlinarith
  have h3 : x*x*x ≤ x*x := mul_le_mul_of_nonneg_right h2 hx
  have h4 : x*x*x*x ≤ x*x*x := mul_le_mul_of_nonneg_right h3 hx
  have hfactor : 0 ≤ (1-x)*(3-x-x^2-x^3) := mul_nonneg (by linarith) (by nlinarith)
  nlinarith

theorem low_chart_square (x y a b : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : x+y ≤ a+b) :
    x^2+y^2 ≤ 2*(a^2+b^2) := by
  nlinarith [mul_nonneg hx hy, sq_nonneg (a-b), mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ a+b+x+y by linarith)]

omit [Fintype I] in
theorem average_fourth_loss (s : Finset I) (x : I → ℝ) (ε : ℝ)
    (hx : ∀ i ∈ s, 0 ≤ x i) (h1 : ∀ i ∈ s, x i ≤ 1)
    (he : ∀ i ∈ s, 1-ε ≤ x i) :
    ∑ i ∈ s, (1-(x i)^4) ≤ (s.card : ℝ)*(4*ε) := by
  calc
    _ ≤ ∑ _i ∈ s, 4*ε := Finset.sum_le_sum (fun i hi => fourth_loss (x i) ε (hx i hi) (h1 i hi) (he i hi))
    _ = _ := by simp

omit [Fintype I] in
theorem trace_tail_bound (s : Finset I) (z : I → ℂ) (ρ : ℝ) (k : ℕ)
    (_hρ : 0 ≤ ρ) (hz : ∀ i ∈ s, ‖z i‖ ≤ ρ) :
    ‖∑ i ∈ s, z i^(k+2)‖ ≤ ρ^k * ∑ i ∈ s, ‖z i‖^2 := by
  calc
    _ ≤ ∑ i ∈ s, ‖z i^(k+2)‖ := norm_sum_le _ _
    _ ≤ ∑ i ∈ s, ρ^k * ‖z i‖^2 := by
      apply Finset.sum_le_sum
      intro i hi
      rw [norm_pow, pow_add]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (norm_nonneg _) (hz i hi) k) (sq_nonneg _)
    _ = _ := by rw [Finset.mul_sum]

-- Column isometry partial-coordinate compression: actual finite complex Gram.
omit [Fintype J] in
theorem partial_gram [DecidableEq J] (a b : I → J → ℂ) (i : I) (j k : J)
    (hb : ∑ l, star (b l j) * b l k = if j=k then 1 else 0) :
    (∑ l, star (a i j*b l j)*(a i k*b l k)) =
      if j=k then star (a i j)*a i k else 0 := by
  classical
  simp only [star_mul]
  calc
    _ = ∑ l, (star (a i j)*a i k)*(star (b l j)*b l k) := by
      apply Finset.sum_congr rfl; intro l hl; ring
    _ = _ := by rw [← Finset.mul_sum, hb]; split <;> simp_all

theorem crossed_column_overlap (p q : I → ℝ) (M : ℝ)
    (hq : ∀ i, 0 ≤ q i) (hp : ∀ i, p i ≤ M) (hs : ∑ i, q i = 1) :
    (∑ i, p i*q i) ≤ M := by
  calc
    _ ≤ ∑ i, M*q i := Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_right (hp i) (hq i))
    _ = M := by rw [← Finset.mul_sum, hs, mul_one]

theorem drop_incidence_squared (f : I → J → ℝ) (pick : I → J) :
    ∑ i, (f i (pick i))^2 ≤ ∑ i, ∑ j, (f i j)^2 := by
  classical
  apply Finset.sum_le_sum
  intro i _
  exact Finset.single_le_sum (fun j _ => sq_nonneg (f i j)) (Finset.mem_univ _)

omit [Fintype I] [Fintype J] in
theorem partition_distinct_has_crossing (p q : I → J)
    (h : ¬ ∀ i j, p i = p j ↔ q i = q j) :
    (∃ i j, p i = p j ∧ q i ≠ q j) ∨ (∃ i j, q i = q j ∧ p i ≠ p j) := by
  classical
  by_contra hn
  apply h
  intro i j
  constructor
  · intro hp
    by_contra hq
    exact hn (Or.inl ⟨i,j,hp,hq⟩)
  · intro hq
    by_contra hp
    exact hn (Or.inr ⟨i,j,hq,hp⟩)

-- Actual permutation empirical tail controls via finite sums.
theorem permutation_sum_abs (σ : I ≃ I) (E : I → ℝ) :
    (∑ i, |E (σ i)|) = ∑ i, |E i| := Equiv.sum_comp σ (fun i => |E i|)

omit [Fintype I] in
theorem displacement_triangle (E : I → ℝ) (σ τ : I ≃ I) (i : I) :
    |E (τ (σ i))-E i| ≤ |E (τ (σ i))-E (σ i)|+|E (σ i)-E i| := by
  rw [← sub_add_sub_cancel (E (τ (σ i))) (E (σ i)) (E i)]
  exact abs_add_le _ _

theorem empirical_markov (s : Finset I) (w : I → ℝ) (R : ℝ)
    (hw : ∀ i, 0 ≤ w i) (ht : ∀ i ∈ s, R ≤ w i) :
    (s.card : ℝ)*R ≤ ∑ i, w i := threshold_rank s w R hw ht

theorem energy_tail_split [DecidableEq I] (s : Finset I) (w : I → ℝ) (R M : ℝ)
    (hsmall : ∀ i ∈ s, w i^2 ≤ R)
    (hlarge : ∀ i ∈ Finset.univ \ s, w i^2 ≤ M) :
    ∑ i, w i^2 ≤ (s.card : ℝ)*R + ((Finset.univ \ s).card : ℝ)*M := by
  classical
  have hs := Finset.sum_sdiff (s₁ := s) (s₂ := (Finset.univ : Finset I)) (Finset.subset_univ s) (f := fun i => w i^2)
  rw [← hs]
  have h1 := Finset.sum_le_sum hsmall
  have h2 := Finset.sum_le_sum hlarge
  simp at h1 h2
  linarith

theorem positive_squared_closeness (a b : I → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hab : ∀ i, a i ≤ b i) :
    ∑ i, (b i-a i)^2 ≤ (∑ i, b i^2) - ∑ i, a i^2 := by
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_le_sum (fun i _ => by nlinarith [mul_nonneg (ha i) (sub_nonneg.mpr (hab i))])

#print axioms fibre_error
#print axioms fibre_mass_lower
#print axioms fibre_mass_upper
#print axioms decoded_total_mass
#print axioms reciprocal_weight_identity
#print axioms restricted_wiener_error
#print axioms diagonal_square_budget
#print axioms threshold_rank
#print axioms fourth_loss
#print axioms low_chart_square
#print axioms average_fourth_loss
#print axioms trace_tail_bound
#print axioms partial_gram
#print axioms crossed_column_overlap
#print axioms drop_incidence_squared
#print axioms partition_distinct_has_crossing
#print axioms permutation_sum_abs
#print axioms displacement_triangle
#print axioms empirical_markov
#print axioms energy_tail_split
#print axioms positive_squared_closeness

end Bgs.DecoderPartitionConstituents
