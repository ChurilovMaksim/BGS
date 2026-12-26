import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Scoped algebraic and counting results for the December historical review. -/
set_option autoImplicit false
namespace Bgs.HistoricalProofKernels
open Finset

/-- TRACE-142. The words left after centering have no singleton index. -/
theorem centered_words (m p : ℕ) (hp : 0 < p)
    (s : Finset (Fin (2*m) → Fin p))
    (h : ∀ w ∈ s, ∀ j ∈ univ.image w, 2 ≤ (univ.filter fun i => w i = j).card) :
    s.card ≤ p^m * m^(2*m) := by
  classical
  let encode : ((Fin m → Fin p) × (Fin (2*m) → Fin m)) → (Fin (2*m) → Fin p) :=
    fun z => z.1 ∘ z.2
  have sub : s ⊆ univ.image encode := by
    intro w hw
    let t := univ.image w
    have hc : t.card ≤ m := by
      have hh : ∑ _j ∈ t, 2 ≤ ∑ j ∈ t, (univ.filter fun i => w i = j).card :=
        sum_le_sum (h w hw)
      rw [sum_card_fiberwise_eq_card_filter] at hh
      have ht := hh.trans (card_filter_le _ _)
      simp only [sum_const, smul_eq_mul, card_univ, Fintype.card_fin] at ht
      omega
    obtain ⟨e⟩ := Function.Embedding.nonempty_of_card_le
      (show Fintype.card t ≤ Fintype.card (Fin m) by simpa using hc)
    let f : Fin (2*m) → t := fun i => ⟨w i, mem_image_of_mem w (mem_univ i)⟩
    let g : Fin m → Fin p := Function.extend e Subtype.val (fun _ => ⟨0,hp⟩)
    refine mem_image.mpr ⟨(g,e ∘ f), mem_univ _, ?_⟩
    funext i
    exact e.injective.extend_apply (fun x : t => x.val) (fun _ => (⟨0,hp⟩ : Fin p)) (f i)
  apply (card_le_card sub).trans
  apply card_image_le.trans
  simp

/-- TRACE-142. A changed edge gives a nonsingular principal minor. -/
theorem changed_edge {ι K : Type*} [Fintype ι] [Field K]
    (M : Matrix ι ι K) (i j : ι) (hi : M i i = 0)
    (a : M i j ≠ 0) (b : M j i ≠ 0) : 2 ≤ M.rank := by
  let f : Fin 2 → ι := ![i,j]
  have h : (M.submatrix f f).det ≠ 0 := by
    rw [Matrix.det_fin_two]
    simp [f, hi, a, b]
  have h' := Matrix.rank_submatrix_le M f f
  rw [Matrix.rank_of_isUnit _ ((Matrix.isUnit_iff_isUnit_det _).mpr (isUnit_iff_ne_zero.mpr h))] at h'
  simpa using h'

/-- CAYLEY-003. The isolated zero fiber contributes n². -/
theorem cayley_energy {ι : Type*} (s : Finset ι) (r : ι → ℝ) (n C : ℝ)
    (hn : 0 < n) (hc : 1 ≤ C) (mass : ∑ i ∈ s, r i = n^2-n)
    (h : ∀ i ∈ s, 0 ≤ r i ∧ r i ≤ C-1) :
    n^2 + ∑ i ∈ s, (r i)^2 < C*(n+1)^2 := by
  have H : ∑ i ∈ s, (r i)^2 ≤ ∑ i ∈ s, (C-1)*r i := by
    apply sum_le_sum
    intro i hi
    rw [sq]
    exact mul_le_mul_of_nonneg_right (h i hi).2 (h i hi).1
  rw [← mul_sum, mass] at H
  nlinarith [mul_le_mul_of_nonneg_right hc hn.le]

/-- TRACE-096. Discriminant of the angular integral. -/
theorem transmission (t l : ℝ) :
    (t+l*(2-t))^2-4*l^2*(1-t)=t*(t*(1-l)^2+4*l) := by ring

/-- TRACE-115. Exact logarithmic derivative bound after squaring. -/
theorem poisson (r c : ℝ) :
    (1-r^2)^2*(1-c^2) ≤ (1+r^2-2*r*c)^2 := by
  linarith only [sq_nonneg (2*r-(1+r^2)*c)]

/-- TRACE-103. Strict increase for the positive quartic equation. -/
theorem quartic_unique (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a + a^4 = b + b^4 → a = b := by
  intro h
  rcases lt_trichotomy a b with h'|h'|h'
  · linarith [pow_le_pow_left₀ ha h'.le 4]
  · exact h'
  · linarith [pow_le_pow_left₀ hb h'.le 4]

/-- TRACE-101. The last two size implications, after the incidence bounds. -/
theorem primitive_size (d j k : ℕ) (hk : k ≤ 8*j) (hj : j ≤ 2*d) :
    k ≤ 16*d := by omega

set_option exponentiation.threshold 10000 in
/-- TRACE-320. Integer comparisons for the two rate endpoints and margin. -/
theorem leftover :
    58284272^59 * (10^14*10529012)^80 <
      (19656353^2 * 10^7)^80 * 10^(7*59) ∧
    (19656353^2 * 10^7)^625 * 10^(7*461) <
      58284271^461 * (10^14*10529012)^625 ∧
    (241421357 * 19656353 * 10529012 * 10^21)^625 * 1588^461 <
      (10^22 * 19154712^3)^625 * 1000^461 := by decide

/-- RES-014. A high term with a lower norm bound cannot cancel the low part. -/
theorem gap_split (h l M D R : ℝ) (hm : 0 < M) (hr : 0 < R)
    (large : 16*M^2 < D*R) (high : h = 0 ∨ D ≤ 4*M*|h|)
    (low : R*|l| ≤ 4*M) (cancel : h+l=0) : h=0 ∧ l=0 := by
  have A : h = -l := by linarith
  rcases high with hh|hh
  · exact ⟨hh,by linarith⟩
  rw [A,abs_neg] at hh
  linarith only [large, mul_le_mul_of_nonneg_right hh hr.le,
    mul_le_mul_of_nonneg_left low hm.le]

/-- RES-015. A single dominant exponent beats the other three atoms. -/
theorem single_gap (x : ℝ) (hx : 5/2 ≤ x) : 2*x+1 < x^2 := by
  nlinarith [sq_nonneg (x-5/2)]

/-- TRACE-324. Parity swap assuming the excursion function is even. -/
theorem parity_swap {K : Type*} [CommRing K] (r : K → K)
    (h : ∀ x, r (-x)=r x) (a b : K) : r (a-b)=r (b-a) := by
  rw [← h (a-b), neg_sub]

/-- TRACE-1422. Greedy choice for any energy satisfying the parallelogram law. -/
theorem greedy_signs {V : Type*} [AddCommGroup V] (E : V → ℝ)
    (law : ∀ x y, E (x+y)+E (x-y)=2*(E x+E y))
    (l : List V) (x : V) :
    ∃ ys : List V, List.Forall₂ (fun y z => y=z ∨ y= -z) ys l ∧
      E (x+ys.sum) ≤ E x + (l.map E).sum := by
  induction l generalizing x with
  | nil => exact ⟨[], .nil, by simp⟩
  | cons y l ih =>
    have step : ∃ z, (z=y ∨ z= -y) ∧ E (x+z) ≤ E x + E y := by
      by_cases h : E (x+y) ≤ E x + E y
      · exact ⟨y, Or.inl rfl, h⟩
      · exact ⟨-y, Or.inr rfl, by rw [← sub_eq_add_neg]; linarith [law x y]⟩
    obtain ⟨z,hz,he⟩ := step
    obtain ⟨ys,hy,hE⟩ := ih (x+z)
    refine ⟨z::ys,.cons hz hy,?_⟩
    simp only [List.sum_cons,List.map_cons,← add_assoc]
    exact hE.trans (by linarith)

/-- FM-011. The squared norm of the centered Vandermonde derivative row. -/
theorem centered_row (h : ℕ) :
    12 * (2 * ∑ i ∈ range h, ((i : ℝ) + 1)^2) =
      (2*(h : ℝ)+1) * ((2*(h : ℝ)+1)^2-1) := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [sum_range_succ]
    push_cast
    linarith only [ih]

/-- RES-015. Product coercivity from three chain estimates. -/
theorem product_coercivity (a b e x y z u c : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (he : 0 ≤ e) (hu : 0 ≤ u) (hc : c ≤ 1)
    (hx : a*u ≤ x) (hy : b*u ≤ y) (hz : c*a*b*u ≤ z) :
    c*(a+e)*(b+e)*u ≤ z+e*(x+y)+e^2*u := by
  have H := mul_le_mul_of_nonneg_left (add_le_add hx hy) he
  have K := mul_le_mul_of_nonneg_right hc (show 0 ≤ e*(a+b+e)*u by positivity)
  linarith only [hz,H,K]

/-- RES-021. Quadratic hyperbolic growth from the trace recurrence. -/
theorem orbit_growth (a : ℕ → ℝ) (d : ℝ) (hd : 0 ≤ d)
    (h0 : a 0 = 1) (h1 : a 1 = 1+d)
    (step : ∀ n, a (n+2) = 2*(1+d)*a (n+1)-a n) (n : ℕ) :
    1+(n : ℝ)^2*d ≤ a n ∧ (2*(n : ℝ)+1)*d ≤ a (n+1)-a n := by
  induction n with
  | zero => simp [h0,h1]
  | succ n ih =>
    have H : 1+((n : ℝ)+1)^2*d ≤ a (n+1) := by linarith [ih.1,ih.2]
    have K : 1 ≤ a (n+1) := by
      exact le_trans (le_add_of_nonneg_right (by positivity)) H
    constructor
    · simpa only [Nat.cast_succ] using H
    · rw [Nat.cast_succ]
      change _ ≤ a (n+2) - a (n+1)
      linarith only [step n, ih.2, mul_le_mul_of_nonneg_left K hd]
#print axioms centered_words
#print axioms changed_edge
#print axioms cayley_energy
#print axioms transmission
#print axioms poisson
#print axioms quartic_unique
#print axioms primitive_size
#print axioms leftover
#print axioms gap_split
#print axioms single_gap
#print axioms parity_swap
#print axioms greedy_signs
#print axioms centered_row
#print axioms product_coercivity
#print axioms orbit_growth
end Bgs.HistoricalProofKernels
