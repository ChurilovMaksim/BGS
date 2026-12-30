import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Finite positive tail and signed aggregation inequalities; no microscopic
asymptotic conclusion is formalized. -/
namespace Bgs.BoundedDegreeTail
open scoped BigOperators

theorem weightedTail {ι : Type*} (s : Finset ι) (w v : ι → ℝ) (c M : ℝ)
    (hc : 0 < c) (hw : ∀ i ∈ s,0 ≤ w i) (hv : ∀ i ∈ s,c≤v i)
    (hM : ∑ i ∈ s,v i*w i ≤ M) : ∑ i ∈ s,w i ≤ M/c := by
  apply (le_div_iff₀ hc).mpr
  have h : (∑ i ∈ s,w i)*c ≤ ∑ i ∈ s,v i*w i := by
    rw [Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i hi
    have h := mul_le_mul_of_nonneg_right (hv i hi) (hw i hi)
    simpa [mul_comm] using h
  exact h.trans hM

theorem groupedSignedTail {ι : Type*} (s : Finset ι) (p q : ι → ℝ)
    (hp : ∀ i ∈ s,0 ≤ p i) (hq : ∀ i ∈ s,0 ≤ q i) :
    ∑ i ∈ s,|p i-q i| ≤ (∑ i ∈ s,p i)+(∑ i ∈ s,q i) := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i hi
  have h := abs_sub_le (p i) 0 (q i)
  simpa [abs_of_nonneg (hp i hi),abs_of_nonneg (hq i hi),abs_of_nonpos (neg_nonpos.mpr (hq i hi))] using h

theorem remainderBudget (whole head tail E : ℝ) (h : whole = head+tail)
    (ht : |tail|≤E) : |whole|≤|head|+E := by
  rw [h]
  have hh := abs_add_le head tail
  linarith

end Bgs.BoundedDegreeTail

#print axioms Bgs.BoundedDegreeTail.weightedTail
#print axioms Bgs.BoundedDegreeTail.groupedSignedTail
#print axioms Bgs.BoundedDegreeTail.remainderBudget
