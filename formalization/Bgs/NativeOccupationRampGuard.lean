import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bgs.NativeOccupationRamp

/-- Two distinct opposite-sign cycles leave exactly one mixed quadratic, with
opposite diagonal signs after 45-degree rotation. -/
theorem signed_mixed_saddle (u v c : ℝ) :
    c*((u+v)^2-(u-v)^2)=4*c*u*v := by ring

/-- Seven one-step factors per selected pair and a forest of common edges
leave a full inverse power per cancellation. All exponents are doubled. -/
theorem matched_edge_power (m k nu common single : ℤ)
    (hk : k=m-2*nu) (hs : single=2*m-7*nu-2*common) :
    -5*nu-single+2*(k-common) = -2*nu := by omega

/-- Up to eight excluded edges leave the d−4 numerator for two pinned
repeat labels. The constants apply to both colors of exclusive edges. -/
theorem pinned_matching_count (d n : ℕ) (h : 2*d ≤ 32*n+8) :
    d ≤ 16*n+4 := by omega

/-- One repeat-mark positive contribution absorbs every repeated
occupation coefficient; no complex path amplitude was treated as positive. -/
theorem repeated_weight_squeeze (w B t : ℝ) (hw : 1≤w) (hB : 1≤B)
    (ht : 0≤t) : 0≤(w-1)*t ∧ w*t≤(w*B)*t := by
  constructor
  · exact mul_nonneg (by linarith) ht
  · exact mul_le_mul_of_nonneg_right (by nlinarith [mul_nonneg (show 0≤w by linarith) (show 0≤B-1 by linarith)]) ht

/-- Exact aggregate positive majorant before using any native dynamical
estimate or a permutation-counting upper bound. -/
theorem total_positive_squeeze {ι : Type*} (s : Finset ι) (G L R : ι→ℝ)
    (hl : ∀ i∈s, L i≤G i) (hr : ∀ i∈s, G i-L i≤R i) :
    (∑ i∈s,L i) ≤ (∑ i∈s,G i) ∧ (∑ i∈s,G i)-(∑ i∈s,L i) ≤ ∑ i∈s,R i := by
  constructor
  · exact Finset.sum_le_sum hl
  · rw [← Finset.sum_sub_distrib]
    exact Finset.sum_le_sum hr

end Bgs.NativeOccupationRamp

#print axioms Bgs.NativeOccupationRamp.signed_mixed_saddle
#print axioms Bgs.NativeOccupationRamp.matched_edge_power
#print axioms Bgs.NativeOccupationRamp.pinned_matching_count
#print axioms Bgs.NativeOccupationRamp.repeated_weight_squeeze
#print axioms Bgs.NativeOccupationRamp.total_positive_squeeze
