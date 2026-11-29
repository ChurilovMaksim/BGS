import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Spherical transfer and exact rational enclosures

This module formalizes the real inner-product step and the outward scalar
arithmetic in the Pell second-return transfer. It does not verify Weyl moments,
the ordered product, or their error bounds, nor does it prove any limit.
-/

namespace Bgs.PellSphericalTransfer

open scoped InnerProductSpace

private theorem le_of_square_le {x y : ℝ} (hy : 0 ≤ y) (h : x ^ 2 ≤ y ^ 2) : x ≤ y := by
  by_contra! hn
  have hd : 0 < x - y := sub_pos.mpr hn
  have hs : 0 < x + y := by linarith
  nlinarith only [h, mul_pos hd hs]

private theorem square_mono_nonneg {x y : ℝ} (hx : 0 ≤ x) (h : x ≤ y) :
    x ^ 2 ≤ y ^ 2 := by
  have hd : 0 ≤ y - x := sub_nonneg.mpr h
  have hs : 0 ≤ y + x := by linarith
  nlinarith only [mul_nonneg hd hs]

section Geometry

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

private theorem transverse_norm_sq (e x : E) (he : ‖e‖ = 1) (hx : ‖x‖ = 1) :
    ‖x - ⟪x, e⟫_ℝ • e‖ ^ 2 = 1 - ⟪x, e⟫_ℝ ^ 2 := by
  simp only [norm_sub_sq_real, hx, he, real_inner_smul_right, norm_smul,
    mul_one, Real.norm_eq_abs, sq_abs]
  ring

private theorem transverse_inner (e t v : E) (he : ‖e‖ = 1) :
    ⟪t - ⟪t, e⟫_ℝ • e, v - ⟪v, e⟫_ℝ • e⟫_ℝ = ⟪t, v⟫_ℝ - ⟪t, e⟫_ℝ * ⟪v, e⟫_ℝ := by
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_comm e v, real_inner_self_eq_norm_sq, he, one_pow]
  ring

/-- Use the outward square-root enclosures l² ≤ L, 1-L ≤ r² and 1-d²/4 ≤ c².
This is valid in any real inner-product space; completeness is not needed. -/
theorem inner_lower_of_enclosures (e v t : E) (he : ‖e‖ = 1) (hv : ‖v‖ = 1)
    (ht : ‖t‖ = 1) {d L l r c : ℝ} (hd : 0 ≤ d) (hd₂ : d ^ 2 ≤ 2)
    (hChord : ‖v - e‖ ≤ d) (hq : 0 ≤ ⟪t, e⟫_ℝ) (hL : L ≤ ⟪t, e⟫_ℝ ^ 2)
    (hr₀ : 0 ≤ r) (hc₀ : 0 ≤ c)
    (hl : l ^ 2 ≤ L) (hr : 1 - L ≤ r ^ 2) (hc : 1 - d ^ 2 / 4 ≤ c ^ 2) :
    (1 - d ^ 2 / 2) * l - d * c * r ≤ ⟪t, v⟫_ℝ := by
  have hlag : ‖v - e‖ ^ 2 ≤ d ^ 2 := square_mono_nonneg (norm_nonneg _) hChord
  rw [norm_sub_sq_real, he, hv] at hlag
  have ha : 1 - d ^ 2 / 2 ≤ ⟪v, e⟫_ℝ := by linarith
  have ha₀ : 0 ≤ 1 - d ^ 2 / 2 := by linarith
  have hlq : l ≤ ⟪t, e⟫_ℝ := le_of_square_le hq (hl.trans hL)
  have hac : ‖v - ⟪v, e⟫_ℝ • e‖ ≤ d * c := by
    apply le_of_square_le (mul_nonneg hd hc₀)
    rw [transverse_norm_sq e v he hv]
    have hh := square_mono_nonneg ha₀ ha
    have hid : 1 - (1 - d ^ 2 / 2) ^ 2 = d ^ 2 * (1 - d ^ 2 / 4) := by ring
    have hprod := mul_le_mul_of_nonneg_left hc (sq_nonneg d)
    calc
      1 - ⟪v, e⟫_ℝ ^ 2 ≤ 1 - (1 - d ^ 2 / 2) ^ 2 := sub_le_sub_left hh 1
      _ = d ^ 2 * (1 - d ^ 2 / 4) := hid
      _ ≤ d ^ 2 * c ^ 2 := hprod
      _ = (d * c) ^ 2 := by ring
  have htr : ‖t - ⟪t, e⟫_ℝ • e‖ ≤ r := by
    apply le_of_square_le hr₀
    rw [transverse_norm_sq e t he ht]
    linarith
  have hcs := (abs_le.mp (abs_real_inner_le_norm
    (t - ⟪t, e⟫_ℝ • e) (v - ⟪v, e⟫_ℝ • e))).1
  rw [transverse_inner e t v he] at hcs
  have herr := mul_le_mul htr hac (norm_nonneg _) hr₀
  have hmain : (1 - d ^ 2 / 2) * l ≤ ⟪t, e⟫_ℝ * ⟪v, e⟫_ℝ := by
    rw [mul_comm (1 - d ^ 2 / 2) l]
    exact mul_le_mul hlq ha ha₀ hq
  linarith only [hcs, herr, hmain]

/-- The exact spherical bound for a unit reference direction and a chord bound. -/
theorem inner_lower (e v t : E) (he : ‖e‖ = 1) (hv : ‖v‖ = 1) (ht : ‖t‖ = 1)
    {d : ℝ} (hd : 0 ≤ d) (hd₂ : d ^ 2 ≤ 2) (hChord : ‖v - e‖ ≤ d)
    (hq : 0 ≤ ⟪t, e⟫_ℝ) :
    (1 - d ^ 2 / 2) * ⟪t, e⟫_ℝ -
      d * Real.sqrt (1 - d ^ 2 / 4) * Real.sqrt (1 - ⟪t, e⟫_ℝ ^ 2) ≤ ⟪t, v⟫_ℝ := by
  have hr : 0 ≤ 1 - ⟪t, e⟫_ℝ ^ 2 := by
    rw [← transverse_norm_sq e t he ht]
    exact sq_nonneg _
  have hc : 0 ≤ 1 - d ^ 2 / 4 := by linarith
  exact inner_lower_of_enclosures e v t he hv ht hd hd₂ hChord hq (le_refl _)
    (Real.sqrt_nonneg _) (Real.sqrt_nonneg _) (le_refl _)
    (Real.sq_sqrt hr).ge (Real.sq_sqrt hc).ge

/-- The exact estimate for a self-adjoint idempotent, i.e. an orthogonal projection. -/
theorem projection_lower (e v : E) (he : ‖e‖ = 1) (hv : ‖v‖ = 1)
    (P : E → E) (hsym : ∀ x y : E, ⟪P x, y⟫_ℝ = ⟪x, P y⟫_ℝ)
    (hidem : ∀ x : E, P (P x) = P x) {d : ℝ} (hd : 0 ≤ d) (hd₂ : d ^ 2 ≤ 2)
    (hChord : ‖v - e‖ ≤ d) (hq : 0 < ‖P e‖) :
    (1 - d ^ 2 / 2) * ‖P e‖ -
      d * Real.sqrt (1 - d ^ 2 / 4) * Real.sqrt (1 - ‖P e‖ ^ 2) ≤ ‖P v‖ := by
  let t := ‖P e‖⁻¹ • P e
  have ht : ‖t‖ = 1 := by
    dsimp [t]
    rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (inv_nonneg.mpr hq.le),
      inv_mul_cancel₀ hq.ne']
  have hpe : ⟪P e, e⟫_ℝ = ‖P e‖ ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ← hsym (P e) e, hidem]
  have hte : ⟪t, e⟫_ℝ = ‖P e‖ := by
    dsimp [t]
    rw [real_inner_smul_left, hpe, pow_two, ← mul_assoc, inv_mul_cancel₀ hq.ne', one_mul]
  have htv : ⟪t, v⟫_ℝ ≤ ‖P v‖ := calc
    ⟪t, v⟫_ℝ = ‖P e‖⁻¹ * ⟪P e, v⟫_ℝ := real_inner_smul_left _ _ _
    _ = ‖P e‖⁻¹ * ⟪P e, P v⟫_ℝ := by rw [← hsym (P e) v, hidem]
    _ ≤ ‖P e‖⁻¹ * (‖P e‖ * ‖P v‖) :=
      mul_le_mul_of_nonneg_left (real_inner_le_norm _ _) (inv_nonneg.mpr hq.le)
    _ = ‖P v‖ := by rw [← mul_assoc, inv_mul_cancel₀ hq.ne', one_mul]
  have hte₀ : 0 ≤ ⟪t, e⟫_ℝ := by rw [hte]; exact hq.le
  have h := inner_lower e v t he hv ht hd hd₂ hChord hte₀
  rw [hte] at h
  exact h.trans htv

/-- Diagonal witness bound: a unit vector in the kernel of the off-diagonal
projection gives a squared inner product controlled by diagonal mass.
A matrix trace is an instance after scalar-phase alignment of the identity. -/
theorem kernel_witness_sq_add_projection_sq (w v : E) (hw : ‖w‖ = 1) (hv : ‖v‖ = 1)
    (P : E → E) (hsym : ∀ x y : E, ⟪P x, y⟫_ℝ = ⟪x, P y⟫_ℝ)
    (hidem : ∀ x : E, P (P x) = P x) (hw₀ : P w = 0) :
    ⟪w, v⟫_ℝ ^ 2 + ‖P v‖ ^ 2 ≤ 1 := by
  have hvp : ⟪v, P v⟫_ℝ = ‖P v‖ ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, hsym v (P v), hidem]
  have hpy : ‖v - P v‖ ^ 2 + ‖P v‖ ^ 2 = 1 := by
    rw [norm_sub_sq_real, hv, hvp]
    ring
  have hwp : ⟪w, P v⟫_ℝ = 0 := by rw [← hsym, hw₀, inner_zero_left]
  have hcs : |⟪w, v⟫_ℝ| ≤ ‖v - P v‖ := by
    have hh := abs_real_inner_le_norm w (v - P v)
    simpa only [inner_sub_right, hwp, sub_zero, hw, one_mul] using hh
  have hsq := square_mono_nonneg (abs_nonneg _) hcs
  rw [sq_abs] at hsq
  linarith

end Geometry

private theorem trace_of_lower {off trace B C : ℝ}
    (hb : 0 ≤ B) (hoff : B ≤ off) (hdiag : trace ^ 2 + off ^ 2 ≤ 1)
    (hc : 0 ≤ C) (hcert : 1 - C ^ 2 < B ^ 2) : |trace| < C := by
  have hsq := square_mono_nonneg hb hoff
  have htsq : trace ^ 2 < C ^ 2 := by linarith
  by_contra! hn
  have hsq' := square_mono_nonneg hc hn
  rw [sq_abs] at hsq'
  exact (not_lt_of_ge hsq') htsq

/-- Exact decimal enclosure from the maintained spherical-transfer note. -/
theorem published_arithmetic :
    let d : ℝ := 0.10732
    let L : ℝ := (32 / 33) * (0.379 * 3.90774 - (113 / 6250) * 45.92526)
    let l : ℝ := 0.7943465
    let r : ℝ := 0.607465
    let c : ℝ := 0.99856
    let B := (1 - d ^ 2 / 2) * l - d * c * r
    l ^ 2 < L ∧ 1 - L < r ^ 2 ∧ 1 - d ^ 2 / 4 < c ^ 2 ∧
    0 < B ∧ (0.52515 : ℝ) < B ^ 2 ∧ 1 - (0.68910 : ℝ) ^ 2 < B ^ 2 := by
  norm_num

/-- The stronger scalar endgame proposed at the finite Pell dimension u₂₀₇.
The two operator estimates yielding the input enclosures are not verified here. -/
theorem refined_arithmetic :
    let d : ℝ := 0.107316396062
    let L : ℝ := (32 / 33) * (0.379 * 3.90784390 - (113 / 6250) * 45.925156)
    let l : ℝ := 0.79437172
    let r : ℝ := 0.60743195
    let c : ℝ := 0.99855937
    let B := (1 - d ^ 2 / 2) * l - d * c * r
    l ^ 2 < L ∧ 1 - L < r ^ 2 ∧ 1 - d ^ 2 / 4 < c ^ 2 ∧
    0 < B ∧ 1 - (0.689061 : ℝ) ^ 2 < B ^ 2 := by
  norm_num

/-- A conditional trace certificate using the published inputs.
Here t stands for the normalized off-diagonal projection of e. The two
hypotheses about off and trace express its support inequality and the
diagonal trace bound; neither operator-specific premise is silently dropped. -/
theorem published_trace_of_geometry
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (e v t : E) (he : ‖e‖ = 1) (hv : ‖v‖ = 1) (ht : ‖t‖ = 1)
    {off trace : ℝ} (hChord : ‖v - e‖ ≤ 0.10732) (hq : 0 ≤ ⟪t, e⟫_ℝ)
    (hL : (32 / 33) * (0.379 * 3.90774 - (113 / 6250) * 45.92526) ≤ ⟪t, e⟫_ℝ ^ 2)
    (hoff : ⟪t, v⟫_ℝ ≤ off) (htrace : trace ^ 2 + off ^ 2 ≤ 1) :
    |trace| < 0.68910 := by
  rcases published_arithmetic with ⟨hl, hr, hc, hB, _, hcert⟩
  have h := inner_lower_of_enclosures e v t he hv ht
    (by norm_num : (0 : ℝ) ≤ 0.10732) (by norm_num)
    hChord hq hL (by norm_num) (by norm_num) hl.le hr.le hc.le
  exact trace_of_lower hB.le (h.trans hoff) htrace (by norm_num) hcert

/-- Same conditional arithmetic certificate with the tighter finite inputs. -/
theorem refined_trace_of_geometry
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (e v t : E) (he : ‖e‖ = 1) (hv : ‖v‖ = 1) (ht : ‖t‖ = 1)
    {off trace : ℝ} (hChord : ‖v - e‖ ≤ 0.107316396062) (hq : 0 ≤ ⟪t, e⟫_ℝ)
    (hL : (32 / 33) * (0.379 * 3.90784390 - (113 / 6250) * 45.925156) ≤ ⟪t, e⟫_ℝ ^ 2)
    (hoff : ⟪t, v⟫_ℝ ≤ off) (htrace : trace ^ 2 + off ^ 2 ≤ 1) :
    |trace| < 0.689061 := by
  rcases refined_arithmetic with ⟨hl, hr, hc, hB, hcert⟩
  have h := inner_lower_of_enclosures e v t he hv ht
    (by norm_num : (0 : ℝ) ≤ 0.107316396062) (by norm_num)
    hChord hq hL (by norm_num) (by norm_num) hl.le hr.le hc.le
  exact trace_of_lower hB.le (h.trans hoff) htrace (by norm_num) hcert

/-- Exact rational threshold for the folded-grid corollary. The trigonometric
folded-moment inequality itself is not asserted by this arithmetic lemma. -/
theorem refined_grid_arithmetic :
    let N : ℝ := 8580979595478143954656616202175343242743343779428011232600606964941898988567007
    let angle : ℝ := 2 * (22 / 7) * 414 * 16 / N
    (1 - (0.15546949 : ℝ)) * (2 - angle ^ 2 / 2) - 1 > (0.689061 : ℝ) := by
  norm_num

/-- Additional exact arithmetic for the maintained distance and folded-grid figures. -/
theorem published_distance_and_grid_arithmetic :
    let N : ℝ := 8580979595478143954656616202175343242743343779428011232600606964941898988567007
    let angle : ℝ := 2 * (22 / 7) * 414 * 16 / N
    (0.7885 : ℝ) ^ 2 < 2 - 2 * 0.68910 ∧
    0.8446 * (2 - angle ^ 2 / 2) - 1 > (0.68910 : ℝ) := by
  norm_num

end Bgs.PellSphericalTransfer
