import Mathlib.Algebra.BigOperators.Field
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
Real finite spectral consequences used in TRACE-1826 (positive moments and
entropy). The eigenvalues/singular values are scalar input data; this file
does not construct the native hard monitor, prove pressure estimates, establish
a singular-value approximation, or prove the asymptotic BGS statement.
-/
namespace Bgs.FinitePlateauEntropy
open scoped BigOperators
variable {ι : Type*}

/-- Weighted logarithm inequality, proved from the scalar tangent inequality
log t ≤ t - 1; positivity of the mean is derived, not assumed. -/
theorem finite_weighted_log (s : Finset ι) (p x : ι → ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hx : ∀ i ∈ s, 0 < x i)
    (hsum : ∑ i ∈ s, p i = 1) :
    (∑ i ∈ s, p i * Real.log (x i)) ≤ Real.log (∑ i ∈ s, p i * x i) := by
  have hne : s.Nonempty := by
    by_contra h
    have he : s = ∅ := Finset.not_nonempty_iff_eq_empty.mp h
    simp [he] at hsum
  let M : ℝ := ∑ i ∈ s, p i * x i
  have hM : 0 < M := Finset.sum_pos (fun i hi => mul_pos (hp i hi) (hx i hi)) hne
  have hm : M ≠ 0 := ne_of_gt hM
  have hpt : ∀ i ∈ s, p i * (Real.log (x i) - Real.log M) ≤ p i * (x i / M - 1) := by
    intro i hi
    have hl := Real.log_le_sub_one_of_pos (div_pos (hx i hi) hM)
    rw [Real.log_div (ne_of_gt (hx i hi)) hm] at hl
    exact mul_le_mul_of_nonneg_left hl (le_of_lt (hp i hi))
  have htot := Finset.sum_le_sum hpt
  have hl : (∑ i ∈ s, p i * (Real.log (x i) - Real.log M)) =
      (∑ i ∈ s, p i * Real.log (x i)) - Real.log M := by
    simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hsum, one_mul]
  have hr : (∑ i ∈ s, p i * (x i / M - 1)) = 0 := by
    simp only [mul_sub, mul_one, ← mul_div_assoc, Finset.sum_sub_distrib, ← Finset.sum_div, hsum]
    change M / M - 1 = 0
    rw [div_self hm, sub_self]
  rw [hl,hr] at htot
  exact (sub_nonpos.mp htot)

/-- The exact q=2 and q=1/2 entropy sandwich on the nonzero normalized
finite eigenvalues used in TRACE-1826 at order one. -/
theorem von_neumann_sandwich (s : Finset ι) (p : ι → ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hsum : ∑ i ∈ s, p i = 1) :
    -Real.log (∑ i ∈ s, (p i)^2) ≤ -(∑ i ∈ s, p i * Real.log (p i)) ∧
    -(∑ i ∈ s, p i * Real.log (p i)) ≤ 2 * Real.log (∑ i ∈ s, Real.sqrt (p i)) := by
  constructor
  · have hl := finite_weighted_log s p p hp hp hsum
    simp only [pow_two]
    linarith
  · have hx : ∀ i ∈ s, 0 < (Real.sqrt (p i))⁻¹ := by
      intro i hi
      exact inv_pos.mpr (Real.sqrt_pos.mpr (hp i hi))
    have hu := finite_weighted_log s p (fun i => (Real.sqrt (p i))⁻¹) hp hx hsum
    have hmean : (∑ i ∈ s, p i * (Real.sqrt (p i))⁻¹) =
        ∑ i ∈ s, Real.sqrt (p i) := by
      apply Finset.sum_congr rfl
      intro i hi
      have hs : Real.sqrt (p i) ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (hp i hi))
      have hsq := Real.sq_sqrt (le_of_lt (hp i hi))
      calc
        p i * (Real.sqrt (p i))⁻¹ =
            (Real.sqrt (p i)^2) * (Real.sqrt (p i))⁻¹ := by rw [hsq]
        _ = Real.sqrt (p i) := by field_simp
    have hlog : (∑ i ∈ s, p i * Real.log ((Real.sqrt (p i))⁻¹)) =
        -(∑ i ∈ s, p i * Real.log (p i))/2 := by
      calc
        _ = ∑ i ∈ s, -(p i * Real.log (p i))/2 := by
          apply Finset.sum_congr rfl
          intro i hi
          rw [Real.log_inv, Real.log_sqrt (le_of_lt (hp i hi))]
          ring
        _ = _ := by rw [← Finset.sum_div, Finset.sum_neg_distrib]
    rw [hmean,hlog] at hu
    linarith

/-- Actual real positive powers of the scalar spectrum, not rational
already-powered weights. The partition is disjoint and each bound is finite. -/
theorem real_moment_split [DecidableEq ι] (bulk tail : Finset ι) (x : ι → ℝ)
    (q floor tailCap : ℝ) (hq : 0 < q) (hf : 0 ≤ floor)
    (hdis : Disjoint bulk tail)
    (hbulk : ∀ i ∈ bulk, floor ≤ x i ∧ x i ≤ 1)
    (htail : ∀ i ∈ tail, 0 ≤ x i ∧ x i ≤ tailCap) :
    (bulk.card : ℝ) * floor ^ q ≤ ∑ i ∈ bulk ∪ tail, (x i) ^ q ∧
    (∑ i ∈ bulk ∪ tail, (x i) ^ q) ≤ (bulk.card : ℝ) + (tail.card : ℝ) * tailCap ^ q := by
  rw [Finset.sum_union hdis]
  have hl : (bulk.card : ℝ) * floor ^ q ≤ ∑ i ∈ bulk, (x i) ^ q := by
    simpa [nsmul_eq_mul] using (Finset.sum_le_sum (fun i hi =>
      Real.rpow_le_rpow hf (hbulk i hi).1 (le_of_lt hq)) :
      (∑ _i ∈ bulk, floor ^ q) ≤ ∑ i ∈ bulk, (x i) ^ q)
  have hb : (∑ i ∈ bulk, (x i) ^ q) ≤ (bulk.card : ℝ) := by
    simpa [nsmul_eq_mul,Real.one_rpow] using
      (Finset.sum_le_sum (fun i hi =>
        Real.rpow_le_rpow (le_trans hf (hbulk i hi).1) (hbulk i hi).2 (le_of_lt hq)) :
        (∑ i ∈ bulk, (x i) ^ q) ≤ ∑ _i ∈ bulk, (1:ℝ)^q)
  have ht' : (∑ i ∈ tail, (x i)^q) ≤ (tail.card:ℝ)*tailCap^q := by
    simpa [nsmul_eq_mul] using
      (Finset.sum_le_sum (fun i hi => Real.rpow_le_rpow (htail i hi).1 (htail i hi).2 (le_of_lt hq)) :
        (∑ i ∈ tail, (x i)^q) ≤ ∑ _i ∈ tail, tailCap^q)
  have hn : 0 ≤ ∑ i ∈ tail, (x i)^q :=
    Finset.sum_nonneg (fun i hi => Real.rpow_nonneg (htail i hi).1 q)
  constructor <;> linarith

/-- Finite threshold counting: a known high band gives the lower count,
and strict tail exclusion gives the upper count. No matrix approximation
or native semiclassical count is assumed to be proved here. -/
theorem threshold_count_sandwich [DecidableEq ι] (all good bulk tail : Finset ι)
    (σ : ι → ℝ) (threshold : ℝ)
    (hgood : good ⊆ all) (hcover : all ⊆ bulk ∪ tail)
    (hlower : ∀ i ∈ good, threshold ≤ σ i)
    (hupper : ∀ i ∈ tail, σ i < threshold) :
    good.card ≤ (all.filter (fun i => threshold ≤ σ i)).card ∧
    (all.filter (fun i => threshold ≤ σ i)).card ≤ bulk.card := by
  constructor
  · apply Finset.card_le_card
    intro i hi
    exact Finset.mem_filter.mpr ⟨hgood hi,hlower i hi⟩
  · apply Finset.card_le_card
    intro i hi
    obtain ⟨ha,hσ⟩ := Finset.mem_filter.mp hi
    rcases Finset.mem_union.mp (hcover ha) with hb|ht
    · exact hb
    · exact False.elim ((not_lt_of_ge hσ) (hupper i ht))

/-- Actual power of a squared nonnegative scalar singular value. -/
theorem square_real_power (σ q : ℝ) (hσ : 0 ≤ σ) :
    (σ^2)^q = σ^(2*q) := by
  rw [← Real.rpow_two,Real.rpow_mul hσ]

/-- Squared singular-value moments, with powers computed in ℝ. -/
theorem singular_square_moment_split [DecidableEq ι] (bulk tail : Finset ι)
    (σ : ι → ℝ) (q floor tailCap : ℝ) (hq : 0 < q) (hf : 0 ≤ floor)
    (hdis : Disjoint bulk tail)
    (hbulk : ∀ i ∈ bulk, floor ≤ σ i ∧ σ i ≤ 1)
    (htail : ∀ i ∈ tail, 0 ≤ σ i ∧ σ i ≤ tailCap) :
    (bulk.card : ℝ) * floor^(2*q) ≤ ∑ i ∈ bulk ∪ tail, (σ i)^(2*q) ∧
    (∑ i ∈ bulk ∪ tail, (σ i)^(2*q)) ≤ (bulk.card : ℝ) + (tail.card : ℝ)*tailCap^(2*q) := by
  exact real_moment_split bulk tail σ (2*q) floor tailCap (by linarith) hf hdis hbulk htail

/-- Exact normalization of a real spectral moment; no assumption about
its dependence on N or a positive operator is inserted. -/
theorem normalized_real_moment (s : Finset ι) (x : ι → ℝ) (q : ℝ)
    (hn : ∀ i ∈ s, 0 ≤ x i) (hS : 0 < ∑ i ∈ s, x i) :
    (∑ i ∈ s, (x i / (∑ j ∈ s, x j))^q) =
      (∑ i ∈ s, (x i)^q) / (∑ j ∈ s, x j)^q := by
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro i hi
  exact Real.div_rpow (hn i hi) (le_of_lt hS) q

/-- The exact finite Rényi normalization identity at a nonunit order.
The nonzero spectral moment and trace are derived from positivity and
nonempty support. -/
theorem renyi_normalization (s : Finset ι) (x : ι → ℝ) (q : ℝ)
    (hs : s.Nonempty) (hx : ∀ i ∈ s, 0 < x i)
    (hq : q ≠ 1) :
    (1-q) * (Real.log (∑ i ∈ s, (x i / (∑ j ∈ s, x j))^q) / (1-q)) =
      Real.log (∑ i ∈ s, (x i)^q) - q * Real.log (∑ i ∈ s, x i) := by
  have hS : 0 < ∑ i ∈ s, x i := Finset.sum_pos hx hs
  have hM : 0 < ∑ i ∈ s, (x i)^q :=
    Finset.sum_pos (fun i hi => Real.rpow_pos_of_pos (hx i hi) q) hs
  have hSq : 0 < (∑ i ∈ s, x i)^q := Real.rpow_pos_of_pos hS q
  have hd : 1-q ≠ 0 := sub_ne_zero.mpr (Ne.symm hq)
  rw [normalized_real_moment s x q (fun i hi => le_of_lt (hx i hi)) hS,
    Real.log_div (ne_of_gt hM) (ne_of_gt hSq),Real.log_rpow hS q]
  field_simp [hd]

/-- The actual explicit additive log-scale bound obtained from two-sided
positive scalar comparability, without postulating a logarithmic bound. -/
theorem log_ratio_abs_of_bounds (M R c C : ℝ) (hR : 0 < R) (hc : 0 < c)
    (hlo : c*R ≤ M) (hhi : M ≤ C*R) :
    |Real.log (M/R)| ≤ max |Real.log c| |Real.log C| := by
  have hM : 0 < M := lt_of_lt_of_le (mul_pos hc hR) hlo
  have hlow : c ≤ M/R := (le_div_iff₀ hR).mpr hlo
  have hhigh : M/R ≤ C := (div_le_iff₀ hR).mpr hhi
  have hl := Real.log_le_log hc hlow
  have hu := Real.log_le_log (div_pos hM hR) hhigh
  apply abs_le.mpr
  exact ⟨le_trans (neg_le_neg (le_max_left _ _)) (le_trans (neg_abs_le _) hl),
    le_trans hu (le_trans (le_abs_self _) (le_max_right _ _))⟩

/-- Quantitative nonunit positive-order entropy bound from trace and
q-moment comparability with the same scale R. Constants are explicit and
not uniform as q tends to 1. -/
theorem renyi_log_scale_bound (q R M S cq Cq c1 C1 : ℝ)
    (hq : 0 < q) (hneq : q ≠ 1) (hR : 0 < R) (hcq : 0 < cq) (hc1 : 0 < c1)
    (hMlo : cq*R ≤ M) (hMhi : M ≤ Cq*R) (hSlo : c1*R ≤ S) (hShi : S ≤ C1*R) :
    |(Real.log M - q * Real.log S)/(1-q) - Real.log R| ≤
      (max |Real.log cq| |Real.log Cq| + q*max |Real.log c1| |Real.log C1|)/|1-q| := by
  have hM : 0 < M := lt_of_lt_of_le (mul_pos hcq hR) hMlo
  have hS : 0 < S := lt_of_lt_of_le (mul_pos hc1 hR) hSlo
  have hd : 1-q ≠ 0 := sub_ne_zero.mpr (Ne.symm hneq)
  have he : (Real.log M - q * Real.log S)/(1-q) - Real.log R =
      (Real.log (M/R) - q*Real.log (S/R))/(1-q) := by
    rw [Real.log_div (ne_of_gt hM) (ne_of_gt hR), Real.log_div (ne_of_gt hS) (ne_of_gt hR)]
    field_simp [hd]
    ring
  rw [he,abs_div]
  apply div_le_div_of_nonneg_right _ (abs_nonneg _)
  calc
    |Real.log (M/R) - q*Real.log (S/R)| ≤ |Real.log (M/R)| + |q*Real.log (S/R)| := abs_sub _ _
    _ = |Real.log (M/R)| + q*|Real.log (S/R)| := by rw [abs_mul,abs_of_pos hq]
    _ ≤ _ := add_le_add (log_ratio_abs_of_bounds M R cq Cq hR hcq hMlo hMhi)
      (mul_le_mul_of_nonneg_left (log_ratio_abs_of_bounds S R c1 C1 hR hc1 hSlo hShi) (le_of_lt hq))

/-- Order-one entropy at a scale R from the two actual normalized moments.
This is a finite quantified conclusion, not an assumed entropy bound. -/
theorem von_neumann_log_scale_bounds (s : Finset ι) (p : ι → ℝ) (R C₂ Cₕ : ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hsum : ∑ i ∈ s, p i = 1)
    (hR : 0 < R) (h₂ : 0 < C₂) (hₕ : 0 < Cₕ)
    (hquad : (∑ i ∈ s, (p i)^2) ≤ C₂/R)
    (hhalf : (∑ i ∈ s, Real.sqrt (p i)) ≤ Cₕ*Real.sqrt R) :
    Real.log R - Real.log C₂ ≤ -(∑ i ∈ s, p i*Real.log (p i)) ∧
    -(∑ i ∈ s, p i*Real.log (p i)) ≤ Real.log R + 2*Real.log Cₕ := by
  have hs : s.Nonempty := by
    by_contra h
    have he := Finset.not_nonempty_iff_eq_empty.mp h
    simp [he] at hsum
  have hpos₂ : 0 < ∑ i ∈ s, (p i)^2 :=
    Finset.sum_pos (fun i hi => pow_pos (hp i hi) _) hs
  have hposh : 0 < ∑ i ∈ s, Real.sqrt (p i) :=
    Finset.sum_pos (fun i hi => Real.sqrt_pos.mpr (hp i hi)) hs
  have hlog₂ := Real.log_le_log hpos₂ hquad
  rw [Real.log_div (ne_of_gt h₂) (ne_of_gt hR)] at hlog₂
  have hlogh := Real.log_le_log hposh hhalf
  rw [Real.log_mul (ne_of_gt hₕ) (ne_of_gt (Real.sqrt_pos.mpr hR)),
    Real.log_sqrt (le_of_lt hR)] at hlogh
  obtain ⟨hl,hu⟩ := von_neumann_sandwich s p hp hsum
  constructor <;> linarith

/-- Direct moment bound for the supplied squared scalar singular values. -/
theorem squared_spectrum_moment_split [DecidableEq ι] (bulk tail : Finset ι)
    (σ : ι → ℝ) (q floor tailCap : ℝ) (hq : 0 < q) (hf : 0 ≤ floor)
    (hdis : Disjoint bulk tail)
    (hbulk : ∀ i ∈ bulk, floor ≤ σ i ∧ σ i ≤ 1)
    (htail : ∀ i ∈ tail, 0 ≤ σ i ∧ σ i ≤ tailCap) :
    (bulk.card : ℝ)*floor^(2*q) ≤ ∑ i ∈ bulk ∪ tail, ((σ i)^2)^q ∧
    (∑ i ∈ bulk ∪ tail, ((σ i)^2)^q) ≤ (bulk.card : ℝ) + (tail.card : ℝ)*tailCap^(2*q) := by
  have he : (∑ i ∈ bulk ∪ tail, ((σ i)^2)^q) =
      ∑ i ∈ bulk ∪ tail, (σ i)^(2*q) := by
    apply Finset.sum_congr rfl
    intro i hi
    apply square_real_power
    rcases Finset.mem_union.mp hi with hb|ht
    · exact le_trans hf (hbulk i hb).1
    · exact (htail i ht).1
  rw [he]
  exact singular_square_moment_split bulk tail σ q floor tailCap hq hf hdis hbulk htail

/-- The finite normalized positive nonunit Rényi entropy itself, bounded
in terms of the supplied raw trace and q-moment comparability constants. -/
theorem finite_renyi_log_scale_bound (s : Finset ι) (x : ι → ℝ)
    (q R cq Cq c1 C1 : ℝ) (hs : s.Nonempty) (hx : ∀ i ∈ s, 0 < x i)
    (hq : 0 < q) (hneq : q ≠ 1) (hR : 0 < R) (hcq : 0 < cq) (hc1 : 0 < c1)
    (hMlo : cq*R ≤ ∑ i ∈ s, (x i)^q) (hMhi : (∑ i ∈ s, (x i)^q) ≤ Cq*R)
    (hSlo : c1*R ≤ ∑ i ∈ s, x i) (hShi : (∑ i ∈ s, x i) ≤ C1*R) :
    |Real.log (∑ i ∈ s, (x i / (∑ j ∈ s, x j))^q)/(1-q) - Real.log R| ≤
      (max |Real.log cq| |Real.log Cq| + q*max |Real.log c1| |Real.log C1|)/|1-q| := by
  have he := renyi_normalization s x q hs hx hneq
  have hd : 1-q ≠ 0 := sub_ne_zero.mpr (Ne.symm hneq)
  have hn : Real.log (∑ i ∈ s, (x i / (∑ j ∈ s, x j))^q)/(1-q) =
      (Real.log (∑ i ∈ s, (x i)^q) - q*Real.log (∑ i ∈ s, x i))/(1-q) := by
    apply (eq_div_iff hd).mpr
    rw [mul_comm]
    exact he
  rw [hn]
  exact renyi_log_scale_bound q R _ _ cq Cq c1 C1 hq hneq hR hcq hc1 hMlo hMhi hSlo hShi

/-- Order-one entropy derived directly from raw trace/quadratic/half-order
moment comparability with a common positive scale. All normalization and
the two bounds are part of the proof. -/
theorem normalized_von_neumann_log_scale (s : Finset ι) (x : ι → ℝ)
    (R c C₂ Cₕ : ℝ)
    (hx : ∀ i ∈ s, 0 < x i)
    (hR : 0 < R) (hc : 0 < c) (h₂ : 0 < C₂) (hₕ : 0 < Cₕ)
    (htrace : c*R ≤ ∑ i ∈ s, x i)
    (hquad : (∑ i ∈ s, (x i)^2) ≤ C₂*R)
    (hhalf : (∑ i ∈ s, Real.sqrt (x i)) ≤ Cₕ*R) :
    Real.log R - Real.log (C₂/c^2) ≤
      -(∑ i ∈ s, (x i/(∑ j ∈ s, x j))*Real.log (x i/(∑ j ∈ s, x j))) ∧
    -(∑ i ∈ s, (x i/(∑ j ∈ s, x j))*Real.log (x i/(∑ j ∈ s, x j))) ≤
      Real.log R + 2*Real.log (Cₕ/Real.sqrt c) := by
  let S : ℝ := ∑ i ∈ s, x i
  let p : ι → ℝ := fun i => x i/S
  have hS : 0 < S := lt_of_lt_of_le (mul_pos hc hR) htrace
  have hp : ∀ i ∈ s, 0 < p i := fun i hi => div_pos (hx i hi) hS
  have hpsum : ∑ i ∈ s, p i = 1 := by
    unfold p
    rw [← Finset.sum_div]
    exact div_self (ne_of_gt hS)
  have hsq : (∑ i ∈ s, (p i)^2) = (∑ i ∈ s, (x i)^2)/S^2 := by
    unfold p
    have hh := normalized_real_moment s x 2 (fun i hi => le_of_lt (hx i hi)) hS
    simpa only [Real.rpow_two,S] using hh
  have hsqrt : (∑ i ∈ s, Real.sqrt (p i)) = (∑ i ∈ s, Real.sqrt (x i))/Real.sqrt S := by
    unfold p
    have hh := normalized_real_moment s x (1/2) (fun i hi => le_of_lt (hx i hi)) hS
    simpa only [← Real.sqrt_eq_rpow,S] using hh
  have hs2 : (c*R)^2 ≤ S^2 := by
    have hcr : 0 < c*R := mul_pos hc hR
    nlinarith [mul_nonneg (sub_nonneg.mpr htrace : 0 ≤ S-c*R) (show 0 ≤ S+c*R by positivity)]
  have hquad' : (∑ i ∈ s, (p i)^2) ≤ (C₂/c^2)/R := by
    rw [hsq]
    calc
      _ ≤ (C₂*R)/S^2 := div_le_div_of_nonneg_right hquad (sq_nonneg S)
      _ ≤ (C₂*R)/(c*R)^2 := div_le_div_of_nonneg_left (by positivity) (by positivity) hs2
      _ = _ := by field_simp [ne_of_gt hc,ne_of_gt hR]
  have hsroot : Real.sqrt (c*R) ≤ Real.sqrt S := Real.sqrt_le_sqrt htrace
  have hhpos : 0 < Real.sqrt (c*R) := Real.sqrt_pos.mpr (mul_pos hc hR)
  have hhalf' : (∑ i ∈ s, Real.sqrt (p i)) ≤ (Cₕ/Real.sqrt c)*Real.sqrt R := by
    rw [hsqrt]
    calc
      _ ≤ (Cₕ*R)/Real.sqrt S := div_le_div_of_nonneg_right hhalf (Real.sqrt_nonneg _)
      _ ≤ (Cₕ*R)/Real.sqrt (c*R) := div_le_div_of_nonneg_left (by positivity) hhpos hsroot
      _ = _ := by
        rw [Real.sqrt_mul (le_of_lt hc)]
        have hr := Real.sq_sqrt (le_of_lt hR)
        field_simp [ne_of_gt (Real.sqrt_pos.mpr hc),ne_of_gt (Real.sqrt_pos.mpr hR)]
        nlinarith
  exact von_neumann_log_scale_bounds s p R (C₂/c^2) (Cₕ/Real.sqrt c) hp hpsum hR
    (by positivity) (by positivity) hquad' hhalf'

/-- Min-entropy finite bound from an actual maximizing supplied eigenvalue
and trace comparability. The normalized maximum property is also proved. -/
theorem finite_min_entropy_log_scale (s : Finset ι) (x : ι → ℝ) (i₀ : ι)
    (R c C c₀ : ℝ) (hi₀ : i₀∈s) (hxnonneg : ∀ i∈s, 0 ≤ x i)
    (hxmax : ∀ i∈s, x i ≤ x i₀)
    (hR : 0 < R) (hc : 0 < c) (hc₀ : 0 < c₀)
    (hmax : c₀ ≤ x i₀ ∧ x i₀ ≤ 1)
    (hSlo : c*R ≤ ∑ i ∈ s, x i) (hShi : (∑ i ∈ s, x i) ≤ C*R) :
    (∀ i∈s, 0 ≤ x i/(∑ j ∈ s, x j)) ∧
    (∑ i ∈ s, x i/(∑ j ∈ s, x j)) = 1 ∧
    (∀ i∈s, x i/(∑ j ∈ s, x j) ≤ x i₀/(∑ j ∈ s, x j)) ∧
    (∃ i∈s, x i/(∑ j ∈ s, x j) = x i₀/(∑ j ∈ s, x j)) ∧
    Real.log R + Real.log c ≤ -Real.log (x i₀/(∑ j ∈ s, x j)) ∧
    -Real.log (x i₀/(∑ j ∈ s, x j)) ≤ Real.log R + Real.log C - Real.log c₀ := by
  let S : ℝ := ∑ i ∈ s, x i
  have hS : 0 < S := lt_of_lt_of_le (mul_pos hc hR) hSlo
  have hx : 0 < x i₀ := lt_of_lt_of_le hc₀ hmax.1
  have hC : 0 < C := by
    have hh : 0 < C*R := lt_of_lt_of_le hS hShi
    exact pos_of_mul_pos_left hh (le_of_lt hR)
  have hloglo := Real.log_le_log (mul_pos hc hR) hSlo
  rw [Real.log_mul (ne_of_gt hc) (ne_of_gt hR)] at hloglo
  have hloghi := Real.log_le_log hS hShi
  rw [Real.log_mul (ne_of_gt hC) (ne_of_gt hR)] at hloghi
  have hxlo := Real.log_le_log hc₀ hmax.1
  have hxhi := Real.log_le_log hx hmax.2
  rw [Real.log_one] at hxhi
  have hnorm : (∑ i ∈ s, x i/(∑ j ∈ s, x j)) = 1 := by
    rw [← Finset.sum_div]
    exact div_self (ne_of_gt hS)
  refine ⟨fun i hi => div_nonneg (hxnonneg i hi) (le_of_lt hS),hnorm,
    fun i hi => div_le_div_of_nonneg_right (hxmax i hi) (le_of_lt hS),⟨i₀,hi₀,rfl⟩,?_⟩
  rw [Real.log_div (ne_of_gt hx) (ne_of_gt hS)]
  constructor <;> linarith

/-- Finite quantitative pressure-slope error from the entropy error at the
exact scale N^4 λ^(-h D). The source's actual asymptotic entropy bound and
h(N)→∞ are intentionally not assumed proved by this lemma. -/
theorem pressure_slope_error (N lam h D entropy K : ℝ)
    (hN : 0 < N) (hlam : 1 < lam) (hh : 0 < h)
    (herr : |entropy - Real.log (N^4 * lam^(-h*D))| ≤ K) :
    |(4*Real.log N-entropy)/(h*Real.log lam)-D| ≤ K/(h*Real.log lam) := by
  have hl : 0 < lam := by linarith
  have hlog : 0 < Real.log lam := Real.log_pos hlam
  have hden : 0 < h*Real.log lam := mul_pos hh hlog
  have hscale : Real.log (N^4*lam^(-h*D)) = 4*Real.log N-h*D*Real.log lam := by
    rw [Real.log_mul (ne_of_gt (pow_pos hN _)) (ne_of_gt (Real.rpow_pos_of_pos hl _)),
      Real.log_pow,Real.log_rpow hl]
    ring
  rw [hscale] at herr
  have he : (4*Real.log N-entropy)/(h*Real.log lam)-D =
      - (entropy-(4*Real.log N-h*D*Real.log lam))/(h*Real.log lam) := by
    field_simp [ne_of_gt hden,ne_of_gt hh,ne_of_gt hlog]
    ring
  rw [he,abs_div,abs_neg,abs_of_pos hden]
  exact div_le_div_of_nonneg_right herr (le_of_lt hden)

/-- Correct lower and upper bands may be different. A near-one subset
provides the lower moment count, whereas a bulk/tail partition supplies
the upper moment estimate. This matches the two different constructions
in TRACE-1826 rather than requiring every upper-rank bulk value near one. -/
theorem positive_moment_scale_separate_bands [DecidableEq ι]
    (near bulk tail : Finset ι) (x : ι → ℝ) (q floor tailCap R c C E : ℝ)
    (hq : 0 < q) (hf : 0 ≤ floor)
    (hdis : Disjoint bulk tail) (hnear : near ⊆ bulk ∪ tail)
    (hnearval : ∀ i ∈ near, floor ≤ x i)
    (hbulk : ∀ i ∈ bulk, 0 ≤ x i ∧ x i ≤ 1)
    (htail : ∀ i ∈ tail, 0 ≤ x i ∧ x i ≤ tailCap)
    (hnearcount : c*R ≤ (near.card : ℝ))
    (hbulkcount : (bulk.card : ℝ) ≤ C*R)
    (htailbudget : (tail.card : ℝ)*tailCap^q ≤ E*R) :
    (c*floor^q)*R ≤ ∑ i ∈ bulk ∪ tail, (x i)^q ∧
    (∑ i ∈ bulk ∪ tail, (x i)^q) ≤ (C+E)*R := by
  constructor
  · calc
      _ = (c*R)*floor^q := by ring
      _ ≤ (near.card:ℝ)*floor^q := mul_le_mul_of_nonneg_right hnearcount (Real.rpow_nonneg hf q)
      _ ≤ ∑ i ∈ near, (x i)^q := by
        simpa [nsmul_eq_mul] using
          (Finset.sum_le_sum (fun i hi => Real.rpow_le_rpow hf (hnearval i hi) (le_of_lt hq)) :
            (∑ _i ∈ near, floor^q) ≤ ∑ i ∈ near, (x i)^q)
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg hnear (fun i hi _ =>
        Real.rpow_nonneg (by
          rcases Finset.mem_union.mp hi with hb|ht
          · exact (hbulk i hb).1
          · exact (htail i ht).1) q)
  · have hu := (real_moment_split bulk tail x q 0 tailCap hq (by norm_num) hdis hbulk htail).2
    calc
      _ ≤ (bulk.card:ℝ)+(tail.card:ℝ)*tailCap^q := hu
      _ ≤ C*R+E*R := add_le_add hbulkcount htailbudget
      _ = _ := by ring

open Filter
/-- The pressure-slope limit is a conditional theorem from an eventual
uniform entropy error and clocks tending to infinity. It does not establish
the uniform hard-monitor entropy estimate itself. -/
theorem pressure_slope_limit (N h entropy : ℕ → ℝ) (lam D K : ℝ)
    (hlam : 1 < lam) (hclock : Tendsto h atTop atTop)
    (hdata : ∀ᶠ n in atTop, 0 < N n ∧ 0 < h n ∧
      |entropy n - Real.log ((N n)^4 * lam^(-(h n)*D))| ≤ K) :
    Tendsto (fun n => (4*Real.log (N n)-entropy n)/(h n*Real.log lam)) atTop (nhds D) := by
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  have hlog : 0 < Real.log lam := Real.log_pos hlam
  have hbig : ∀ᶠ n in atTop, (|K|+1)/(ε*Real.log lam) ≤ h n :=
    Filter.tendsto_atTop.mp hclock _
  filter_upwards [hbig,hdata] with n hn hd
  obtain ⟨hN,hh,herr⟩ := hd
  have he := pressure_slope_error (N n) lam (h n) D (entropy n) K hN hlam hh herr
  have hsmall : K/(h n*Real.log lam) < ε := by
    apply (div_lt_iff₀ (mul_pos hh hlog)).mpr
    have hprod := (div_le_iff₀ (mul_pos hε hlog)).mp hn
    nlinarith [le_abs_self K]
  rw [Real.dist_eq]
  exact lt_of_le_of_lt he hsmall

#print axioms finite_weighted_log
#print axioms von_neumann_sandwich
#print axioms real_moment_split
#print axioms threshold_count_sandwich
#print axioms square_real_power
#print axioms singular_square_moment_split
#print axioms normalized_real_moment
#print axioms renyi_normalization
#print axioms log_ratio_abs_of_bounds
#print axioms renyi_log_scale_bound
#print axioms von_neumann_log_scale_bounds
#print axioms squared_spectrum_moment_split
#print axioms finite_renyi_log_scale_bound
#print axioms normalized_von_neumann_log_scale
#print axioms finite_min_entropy_log_scale
#print axioms pressure_slope_error
#print axioms positive_moment_scale_separate_bands
#print axioms pressure_slope_limit
end Bgs.FinitePlateauEntropy
