import Bgs.Trace307ScalarStability
import Mathlib

/-!
The vector/dual-row to scalar quotient bridge used in Section 2 of
`record/audits/legacy_batch99_20261227/trace307-robust.md`.

The phase-aligned directions, their norm errors, the fresh chain norm
bounds, and the overlap lower bound are hypotheses. Neither unavailable
historical vectors nor an eigensolver/interval receipt are reconstructed.
This is not a proof of the numerical TRACE307 claim or of H4.
-/

namespace Bgs.Trace307WindowStability

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]

/-- Exact vector-chain numerator comparison for independently aligned row
and column witnesses. The mixed second-order error is retained. -/
theorem window_numerator_error (P : E →L[ℂ] E)
    (wf wo : E →L[ℂ] ℂ) (vf vo : E) (a b F B G : ℝ)
    (ha : ‖vo-vf‖ ≤ a) (hb : ‖wo-wf‖ ≤ b)
    (hF : ‖P vf‖ ≤ F) (hB0 : 0 ≤ B) (hG0 : 0 ≤ G)
    (hB : ∀ v : E, ‖wf (P v)‖ ≤ B*‖v‖)
    (hG : ∀ v : E, ‖P v‖ ≤ G*‖v‖) :
    ‖wo (P vo)-wf (P vf)‖ ≤ b*F+a*B+a*b*G := by
  have hb0 : 0 ≤ b := (norm_nonneg _).trans hb
  have hrow : ‖(wo-wf) (P vf)‖ ≤ b*F := by
    calc
      _ ≤ ‖wo-wf‖ * ‖P vf‖ := (wo-wf).le_opNorm (P vf)
      _ ≤ b*F := mul_le_mul hb hF (norm_nonneg _) hb0
  have hcol : ‖wf (P (vo-vf))‖ ≤ a*B := by
    calc
      _ ≤ B*‖vo-vf‖ := hB _
      _ ≤ B*a := mul_le_mul_of_nonneg_left ha hB0
      _ = a*B := by ring
  have hcross : ‖(wo-wf) (P (vo-vf))‖ ≤ a*b*G := by
    calc
      _ ≤ ‖wo-wf‖ * ‖P (vo-vf)‖ := (wo-wf).le_opNorm (P (vo-vf))
      _ ≤ b*(G*a) := mul_le_mul hb
        ((hG _).trans (mul_le_mul_of_nonneg_left ha hG0)) (norm_nonneg _) hb0
      _ = a*b*G := by ring
  have heq : wo (P vo)-wf (P vf) =
      (wo-wf) (P vf) + wf (P (vo-vf)) + (wo-wf) (P (vo-vf)) := by
    simp only [ContinuousLinearMap.sub_apply, map_sub]
    ring
  rw [heq]
  calc
    _ ≤ ‖(wo-wf) (P vf) + wf (P (vo-vf))‖ + ‖(wo-wf) (P (vo-vf))‖ :=
      norm_add_le _ _
    _ ≤ ‖(wo-wf) (P vf)‖ + ‖wf (P (vo-vf))‖ + ‖(wo-wf) (P (vo-vf))‖ :=
      add_le_add (norm_add_le _ _) le_rfl
    _ ≤ b*F+a*B+a*b*G := add_le_add (add_le_add hrow hcol) hcross

/-- Overlap comparison. It is enough that the old column and fresh dual
row have norm one; the historical row need not be the column's adjoint. -/
theorem window_overlap_error (wf wo : E →L[ℂ] ℂ) (vf vo : E) (a b : ℝ)
    (hvo : ‖vo‖ = 1) (hwf : ‖wf‖ = 1)
    (ha : ‖vo-vf‖ ≤ a) (hb : ‖wo-wf‖ ≤ b) :
    ‖wo vo-wf vf‖ ≤ a+b := by
  have heq : wo vo-wf vf = (wo-wf) vo + wf (vo-vf) := by
    simp only [ContinuousLinearMap.sub_apply, map_sub]
    ring
  have hrow : ‖(wo-wf) vo‖ ≤ b := by
    calc
      _ ≤ ‖wo-wf‖ * ‖vo‖ := (wo-wf).le_opNorm vo
      _ = ‖wo-wf‖ := by rw [hvo, mul_one]
      _ ≤ b := hb
  have hcol : ‖wf (vo-vf)‖ ≤ a := by
    calc
      _ ≤ ‖wf‖ * ‖vo-vf‖ := wf.le_opNorm (vo-vf)
      _ = ‖vo-vf‖ := by rw [hwf, one_mul]
      _ ≤ a := ha
  rw [heq]
  calc
    _ ≤ ‖(wo-wf) vo‖ + ‖wf (vo-vf)‖ := norm_add_le _ _
    _ ≤ b+a := add_le_add hrow hcol
    _ = a+b := by ring

/-- Uniform robust scalar window bound for actual row/column witnesses:
use the existing quotient theorem after deriving its numerator and
overlap hypotheses. The old overlap bound is explicit, not inferred
from the spectral projector or approximate eigenvalue. -/
theorem window_quotient_error (P : E →L[ℂ] E)
    (wf wo : E →L[ℂ] ℂ) (vf vo : E) (a b F B G C L : ℝ)
    (hvo : ‖vo‖ = 1) (hwf : ‖wf‖ = 1)
    (ha : ‖vo-vf‖ ≤ a) (hb : ‖wo-wf‖ ≤ b)
    (hF : ‖P vf‖ ≤ F) (hB0 : 0 ≤ B) (hG0 : 0 ≤ G)
    (hB : ∀ v : E, ‖wf (P v)‖ ≤ B*‖v‖)
    (hG : ∀ v : E, ‖P v‖ ≤ G*‖v‖)
    (hd₀ : wf vf ≠ 0) (hL : 0 < L) (hden : L ≤ ‖wo vo‖)
    (hc : ‖wf (P vf) / wf vf‖ ≤ C) :
    ‖wo (P vo) / wo vo - wf (P vf) / wf vf‖ ≤
      (b*F+a*B+a*b*G+C*(a+b))/L := by
  exact Bgs.Trace307ScalarStability.quotient_error
    (wf (P vf)) (wo (P vo)) (wf vf) (wo vo)
    (b*F+a*B+a*b*G) (a+b) C L hd₀ hL hden
    (window_numerator_error P wf wo vf vo a b F B G ha hb hF hB0 hG0 hB hG)
    (window_overlap_error wf wo vf vo a b hvo hwf ha hb) hc

/-- Normalization-change factor: if the relative change `q−1` has radius
`e`, bound the exact power `q^n` uniformly for every window length.
The proof works even when |q| exceeds one. -/
theorem normalization_power_error (q : ℂ) (e : ℝ) (he : 0 ≤ e)
    (hq : ‖q-1‖ ≤ e) (n : ℕ) :
    ‖q^n-1‖ ≤ (1+e)^n-1 := by
  have hqn : ‖q‖ ≤ 1+e := by
    calc
      ‖q‖ = ‖(q-1)+1‖ := by congr 1 <;> ring
      _ ≤ ‖q-1‖ + ‖(1 : ℂ)‖ := norm_add_le _ _
      _ ≤ e+1 := by simpa using (add_le_add_right hq (1 : ℝ))
      _ = 1+e := by ring
  have hbase : 0 ≤ 1+e := by linarith
  induction n with
  | zero => simp
  | succ n ih =>
      rw [show q^(n+1)-1 = q*(q^n-1)+(q-1) by rw [pow_succ]; ring]
      calc
        _ ≤ ‖q*(q^n-1)‖+‖q-1‖ := norm_add_le _ _
        _ = ‖q‖*‖q^n-1‖+‖q-1‖ := by rw [norm_mul]
        _ ≤ (1+e)*((1+e)^n-1)+e :=
          add_le_add (mul_le_mul hqn ih (norm_nonneg _) hbase) hq
        _ = (1+e)^(n+1)-1 := by rw [pow_succ]; ring

/-- Exact scalar consequence for normalized chain quotients, after
identifying P(s_old)=(s_new/s_old)^n P(s_new) independently. -/
theorem normalization_quotient_error (q r : ℂ) (e : ℝ) (he : 0 ≤ e)
    (hq : ‖q-1‖ ≤ e) (n : ℕ) :
    ‖q^n*r-r‖ ≤ ((1+e)^n-1)*‖r‖ := by
  rw [show q^n*r-r = (q^n-1)*r by ring, norm_mul]
  exact mul_le_mul_of_nonneg_right (normalization_power_error q e he hq n) (norm_nonneg _)

#print axioms window_numerator_error
#print axioms window_overlap_error
#print axioms window_quotient_error
#print axioms normalization_power_error
#print axioms normalization_quotient_error

end Bgs.Trace307WindowStability
