import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

import Mathlib.Tactic.Ring
-- A cluster's image cannot split across an empty annular gap.
theorem cluster_gap (K r s e d C : ℝ) (hK : 0 ≤ K) (hr : 0 ≤ r)
    (hs : 0 < s) (he : 0 ≤ e) (he' : e ≤ s)
    (hC : K*(r+2) < C) (hd : d ≤ K*(r*s+2*e)) : d < C*s := by
  have h1 : r*s+2*e ≤ (r+2)*s := by linarith
  calc
    d ≤ K*(r*s+2*e) := hd
    _ ≤ K*((r+2)*s) := mul_le_mul_of_nonneg_left h1 hK
    _ = (K*(r+2))*s := by ring
    _ < C*s := mul_lt_mul_of_pos_right hC hs

-- Off-block entry estimate from the true affine spectral residual.
theorem off_block_bound (a d s e c : ℝ) (ha : 0 ≤ a) (hs : 0 < s)
    (hc : 0 < c) (hd : c*s ≤ d) (h : a*d ≤ e) : a ≤ e/(c*s) := by
  apply (le_div_iff₀ (mul_pos hc hs)).2
  exact le_trans (mul_le_mul_of_nonneg_left hd ha) h

-- The chosen gap scale can simultaneously shrink and dominate the residual.
theorem annular_scale_bound (e s t : ℝ) (hs : 0 < s) (ht : 0 ≤ t)
    (h1 : t ≤ s) (h2 : e = t*t) : e/s ≤ t := by
  apply (div_le_iff₀ hs).2
  rw [h2]
  exact mul_le_mul_of_nonneg_left h1 ht

-- Spectral-cut rank from trace one.
theorem selected_rank_bound (p r : ℝ) (hp : 0 < p) (h : r*(p/2) ≤ 1) : r ≤ 2/p := by
  apply (le_div_iff₀ hp).2
  linarith

#print axioms cluster_gap
#print axioms off_block_bound
#print axioms annular_scale_bound
#print axioms selected_rank_bound
